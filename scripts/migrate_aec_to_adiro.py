#!/usr/bin/env python3
"""
Move data and links from the aec_* modules to the adiro_* modules that replace them (#171).

The adiro_* modules are the aec_* modules under new names: their terms, definitions and axioms are those of the aec_* final
releases, so moving is a change of IRIs, nothing else. Every rename is listed in config/module_renames.json.

    mapping [--out FILE]   write the published mapping: one `<old> dcterms:isReplacedBy <new>` per term and per ontology of
                           the final aec_* releases (default: migration/aec_to_adiro.ttl)
    rewrite IN [OUT]       rewrite an RDF file (Turtle, N-Triples, RDF/XML, JSON-LD, TriG, N-Quads: by its extension) to the
                           new IRIs; OUT defaults to IN with ".adiro" before the extension
    links IN [OUT]         rewrite every old IRI in any text file (a list of links, a JSON or CSV export, code), leaving the
                           rest of the text as it is

What changes: a module's ontology IRI (`…/aec_x` -> `…/adiro_x`), the IRI of every term it defines (`…/aec_x#Term` ->
`…/adiro_x#Term`) and the addresses of its example images (`…/aec_x/exampleImage/…`). What does not: a version IRI of an old
release (`…/aec_x/1.0.0`), which keeps naming that release, and every IRI outside ADIRO.

A class or property renamed inside an adiro_* module (config/term_renames.json, #271) or moved from one to another (#277) is
mapped too, so data written against the old IRI of such a term, in an aec_* or an earlier adiro_* release, ends up at the new one.
When the term it was renamed or moved to has since been deprecated, the old IRI is mapped to the term that replaces it,
following dcterms:isReplacedBy in src/ to a term that is not deprecated (#374); config/term_renames.json keeps each move as
it happened.

Data written against an aec_* release older than the final one may also use terms that the final release moved or removed
(see the changelogs); those are not rewritten here.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import module_renames as mr  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MAPPING = Path("migration") / "aec_to_adiro.ttl"
TERM_RENAMES = Path("config") / "term_renames.json"
FORMATS = {".ttl": "turtle", ".nt": "nt", ".rdf": "xml", ".owl": "xml", ".xml": "xml", ".jsonld": "json-ld",
           ".json": "json-ld", ".trig": "trig", ".nq": "nquads", ".n3": "n3"}
DATASET_FORMATS = {"trig", "nquads", "json-ld"}  # the formats that can carry named graphs


def final_release(root, module):
    """The snapshot of the module's last release, or None."""
    import compat_diff

    return compat_diff.latest_snapshot(root, module)


def term_renames(root=ROOT):
    """{old term IRI: new term IRI} from config/term_renames.json: a class or property renamed (#271), or moved to another
    module (#277: `to_module`), with its old IRI kept in the module that released it, deprecated."""
    path = Path(root) / TERM_RENAMES
    if not path.is_file():
        return {}
    entries = json.loads(path.read_text(encoding="utf-8")).get("renames", [])
    return {f"{mr.BASE}{e['module']}#{e['from']}": f"{mr.BASE}{e.get('to_module', e['module'])}#{e['to']}" for e in entries}


def replacements(root=ROOT):
    """{deprecated term IRI: [the IRIs it isReplacedBy]}, read from src/: a term deprecated after it was moved or renamed.

    A term counts as deprecated when it says `owl:deprecated true`, as a boolean or as the string "true" (as the validator
    reads it). Every target is kept: a term replaced by more than one fails only when a migration chain reaches it
    (`final_replacement`), so a split deprecation elsewhere in the suite does not stop the tool."""
    from rdflib import Graph, URIRef
    from rdflib.namespace import DCTERMS, OWL

    graph = Graph()
    for path in sorted((Path(root) / "src").glob("*.ttl")):
        graph.parse(str(path), format="turtle")
    replaced = {}
    for term, value in set(graph.subject_objects(OWL.deprecated)):
        if str(value).lower() != "true":
            continue
        targets = sorted(str(t) for t in graph.objects(term, DCTERMS.isReplacedBy) if isinstance(t, URIRef))
        if targets:
            replaced[str(term)] = targets
    return replaced


def final_replacement(iri, replaced):
    """`iri`, or the term it is replaced by, followed until a term that is not deprecated (#374).

    A cycle fails, and so does a term on the chain that is replaced by more than one: the migration needs one target."""
    chain = [iri]
    while iri in replaced:
        targets = replaced[iri]
        if len(targets) > 1:
            raise SystemExit(f"{iri} isReplacedBy more than one term ({', '.join(targets)}); the migration needs one: "
                             + " -> ".join(chain))
        iri = targets[0]
        if iri in chain:
            raise SystemExit("dcterms:isReplacedBy runs in a cycle: " + " -> ".join(chain + [iri]))
        chain.append(iri)
    return iri


def migration_terms(root=ROOT):
    """term_renames, with each new IRI followed to its final replacement: what the mapping and the rewrite send data to."""
    replaced = replacements(root)
    return {old: final_replacement(new, replaced) for old, new in term_renames(root).items()}


def rename_terms_in_text(text, terms):
    """`text` with each renamed term's IRI replaced by its new IRI (an IRI that only starts the same way is left alone)."""
    if not terms:
        return text
    pattern = re.compile("(%s)(?![\\w-])" % "|".join(re.escape(old) for old in sorted(terms, key=len, reverse=True)))
    return pattern.sub(lambda m: terms[m.group(1)], text)


def mapping_pairs(root=ROOT):
    """(old IRI, new IRI), sorted: each renamed module's ontology and every term its final release defines. A new IRI that
    src/ has since deprecated is followed to its final replacement, so no data lands on a deprecated term (#374)."""
    from rdflib import Graph, URIRef

    renames = mr.load(root)
    replaced = replacements(root)
    terms = migration_terms(root)
    pairs = set(terms.items())
    for new, old in sorted(renames.items()):
        snapshot = final_release(root, old)
        if snapshot is None:
            continue
        graph = Graph().parse(str(snapshot), format="turtle")
        base = mr.BASE + old
        for term in set(graph.subjects()) | set(graph.objects()):
            if isinstance(term, URIRef) and (str(term) == base or str(term).startswith(base + "#")):
                renamed = mr.rename_iri(str(term), renames)
                pairs.add((str(term), final_replacement(terms.get(renamed, renamed), replaced)))
    return sorted(pairs)


def mapping_turtle(root=ROOT):
    lines = [
        "# The IRIs of the aec_* modules and the adiro_* IRIs that replace them (#171), one statement per ontology and term, and the",
        "# classes renamed inside a module since (#271) or moved to another (#277), listed in config/term_renames.json, whose old IRI stays in use, deprecated.",
        "# Generated by scripts/migrate_aec_to_adiro.py mapping, from the final release of each aec_* module.",
        "@prefix dcterms: <http://purl.org/dc/terms/> .",
        "",
    ]
    lines += [f"<{old}> dcterms:isReplacedBy <{new}> ." for old, new in mapping_pairs(root)]
    return "\n".join(lines) + "\n"


def rename_terms_in_graph(graph, terms):
    """`graph` with each renamed term's IRI replaced by its new IRI, as a subject, predicate, object or graph member."""
    from rdflib import URIRef

    if not terms:
        return graph
    for triple in list(graph):
        mapped = tuple(URIRef(terms[str(n)]) if isinstance(n, URIRef) and str(n) in terms else n for n in triple)
        if mapped != triple:
            graph.remove(triple)
            graph.add(mapped)
    return graph


def rewrite_graph_file(source, target, root=ROOT):
    """Parse an RDF file, map every IRI of a renamed module to its new name, and write it in the same format.

    A format that can carry named graphs (TriG, N-Quads, JSON-LD) is read as a dataset: the default graph and every named
    graph are rewritten, and so is a graph name that is an old IRI. Reading JSON-LD as a single graph would silently drop
    the triples of its named graphs (#210 review).
    """
    from rdflib import Dataset, Graph, URIRef
    from rdflib.graph import DATASET_DEFAULT_GRAPH_ID

    fmt = FORMATS.get(Path(source).suffix.lower())
    if fmt is None:
        raise SystemExit(f"{source}: unknown RDF format; use `links` to rewrite it as text")
    renames = mr.load(root)
    terms = migration_terms(root)
    if fmt in DATASET_FORMATS:
        data, out = Dataset(), Dataset()
        data.parse(str(source), format=fmt)
        for prefix, namespace in data.namespaces():
            out.bind(prefix, mr.rewrite_text(str(namespace), renames), override=True, replace=True)
        for graph in data.graphs():
            name = graph.identifier
            if name == DATASET_DEFAULT_GRAPH_ID:
                target_graph = getattr(out, "default_graph", None) or out.default_context  # rdflib 7 renamed it
            else:
                target_graph = out.graph(URIRef(mr.rename_iri(str(name), renames)) if isinstance(name, URIRef) else name)
            for triple in rename_terms_in_graph(mr.rewrite_graph(graph, renames), terms):
                target_graph.add(triple)
    else:
        out = rename_terms_in_graph(mr.rewrite_graph(Graph().parse(str(source), format=fmt), renames), terms)
    Path(target).write_text(out.serialize(format=fmt), encoding="utf-8")


def rewrite_text(text, root=ROOT):
    """The text with every old ontology, term and image address of a renamed module replaced; version IRIs are kept."""
    return rename_terms_in_text(mr.rewrite_text(text, mr.load(root)), migration_terms(root))


def default_target(source):
    source = Path(source)
    return source.with_name(f"{source.stem}.adiro{source.suffix}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_map = sub.add_parser("mapping")
    p_map.add_argument("--out", default=str(ROOT / MAPPING))
    for name in ("rewrite", "links"):
        p = sub.add_parser(name)
        p.add_argument("source")
        p.add_argument("target", nargs="?")
    args = ap.parse_args(argv)
    if args.cmd == "mapping":
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(mapping_turtle(), encoding="utf-8")
        print(f"wrote {args.out}")
        return
    target = args.target or default_target(args.source)
    if args.cmd == "rewrite":
        rewrite_graph_file(args.source, target)
    else:
        Path(target).write_text(rewrite_text(Path(args.source).read_text(encoding="utf-8")), encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
