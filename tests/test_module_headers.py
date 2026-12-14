"""Each live module's header carries the metadata vocabulary catalogues read (#284): one description, the prefix and the
namespace (vann), and the dates of its first release and its last change."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def live_modules():
    rdflib = pytest.importorskip("rdflib")
    for path in sorted((ROOT / "src").glob("*.ttl")):
        graph = rdflib.Graph().parse(str(path), format="turtle")
        ontology = next(graph.subjects(rdflib.RDF.type, rdflib.OWL.Ontology))
        if (ontology, rdflib.OWL.deprecated, None) not in graph:
            yield path.stem, graph, ontology


def one(graph, subject, prop):
    values = list(graph.objects(subject, prop))
    assert len(values) == 1, (subject, prop, values)
    return values[0]


def test_the_description_is_the_introduction():
    """Catalogues show dcterms:description, the documentation shows rdfs:comment: one text, so they cannot disagree."""
    rdflib = pytest.importorskip("rdflib")
    for module, graph, ontology in live_modules():
        assert str(one(graph, ontology, rdflib.DCTERMS.description)) == str(one(graph, ontology, rdflib.RDFS.comment)), module


def test_the_prefix_and_the_namespace_are_declared():
    rdflib = pytest.importorskip("rdflib")
    vann = rdflib.Namespace("http://purl.org/vocab/vann/")
    prefixes = set()
    for module, graph, ontology in live_modules():
        prefix = str(one(graph, ontology, vann.preferredNamespacePrefix))
        assert re.fullmatch(r"ad[a-z]+", prefix), (module, prefix)  # "ad" and the module's role (AGENTS.md)
        assert str(one(graph, ontology, vann.preferredNamespaceUri)) == f"{ontology}#", module
        prefixes.add(prefix)
    assert len(prefixes) == len(list(live_modules())), "each module has its own prefix"


def test_the_dates_are_declared_and_in_order():
    rdflib = pytest.importorskip("rdflib")
    for module, graph, ontology in live_modules():
        issued, modified = one(graph, ontology, rdflib.DCTERMS.issued), one(graph, ontology, rdflib.DCTERMS.modified)
        assert issued.datatype == modified.datatype == rdflib.XSD.date, module
        assert str(issued) <= str(modified), module


def test_the_creation_date_citation_doi_and_status_are_declared():
    """The metadata the FAIR checks of FOOPS! read (#408): dcterms:created (FOOPS! does not read dcterms:issued as a creation
    date), a dcterms:bibliographicCitation naming every author of CITATION.cff, the module and the DOI, the DOI itself
    (bibo:doi, the repository's Zenodo concept DOI, the one the README's badge names) and a bibo:status."""
    rdflib = pytest.importorskip("rdflib")
    bibo = rdflib.Namespace("http://purl.org/ontology/bibo/")
    doi = re.search(r"https://doi\.org/(10\.5281/zenodo\.\d+)", (ROOT / "README.md").read_text(encoding="utf-8")).group(1)
    authors = re.findall(r"family-names: (.+)", (ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert authors
    for module, graph, ontology in live_modules():
        created, issued = one(graph, ontology, rdflib.DCTERMS.created), one(graph, ontology, rdflib.DCTERMS.issued)
        assert created.datatype == rdflib.XSD.date and str(created) == str(issued), module
        citation = str(one(graph, ontology, rdflib.DCTERMS.bibliographicCitation))
        assert str(one(graph, ontology, rdflib.DCTERMS.title)) in citation and f"https://doi.org/{doi}" in citation, module
        assert all(name.strip() in citation for name in authors), (module, "the citation names every author of CITATION.cff")
        # The year after the authors, as citation styles ask: the publication year of the concept DOI, which no release
        # changes (review of #412).
        assert re.search(r"\. \(20\d\d\)\. ADIRO: ", citation), (module, "the citation states the year after the authors")
        assert str(one(graph, ontology, bibo.doi)) == doi, module
        assert one(graph, ontology, bibo.status) == bibo["status/published"], module


LOGO = "https://w3id.org/adiro/img/favicon.png"  # the site's logo (mkdocs.yml, docs/img/favicon.png), through w3id.org/adiro
REPOSITORY = "https://github.com/BuroHappoldMachineLearning/ADIRO"


def test_the_logo_and_the_source_are_declared():
    """The detailed metadata FOOPS! reads (OM3, #458): a logo, and the source the module comes from, the repository that holds
    its documentation, issues, Discussions and decisions."""
    rdflib = pytest.importorskip("rdflib")
    foaf = rdflib.Namespace("http://xmlns.com/foaf/0.1/")
    assert (ROOT / "docs" / "img" / "favicon.png").is_file(), "the logo the header names is published from docs/img/"
    assert "img/favicon.png" in (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), "the header's logo is the site's"
    for module, graph, ontology in live_modules():
        assert one(graph, ontology, foaf.logo) == rdflib.URIRef(LOGO), module
        assert one(graph, ontology, rdflib.DCTERMS.source) == rdflib.URIRef(REPOSITORY), module


def test_the_contributors_are_the_authors_of_the_citation():
    """dcterms:contributor names each author of CITATION.cff by their ORCID IRI (#458), so the two cannot drift apart. An
    author with no ORCID has no IRI to name, so the test asks for one: add it to CITATION.cff, or decide here how to name
    that author."""
    rdflib = pytest.importorskip("rdflib")
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    authors = cff.split("\nauthors:", 1)[1].split("\n", 1)[1]
    authors = authors[: re.search(r"^\S", authors, re.M).start()]  # up to the next top-level key
    entries = re.split(r"^  - ", authors, flags=re.M)[1:]
    assert entries, "CITATION.cff lists its authors"
    orcids = []
    for entry in entries:
        found = re.search(r'orcid: "(https://orcid\.org/\d{4}-\d{4}-\d{4}-\d{3}[\dX])"', entry)
        assert found, ("every author of CITATION.cff has an ORCID", entry.splitlines()[0])
        orcids.append(rdflib.URIRef(found.group(1)))
    for module, graph, ontology in live_modules():
        assert sorted(graph.objects(ontology, rdflib.DCTERMS.contributor)) == sorted(orcids), module


def test_the_compatibility_with_the_previous_release_is_declared():
    """The header states how this release stands to the one before it (#458): owl:backwardCompatibleWith the previous version
    IRI after a MINOR or PATCH release, owl:incompatibleWith it after a MAJOR one (a renamed module's first release included,
    against its predecessor's last release). The release cut writes it (scripts/prepare_release.py), beside owl:priorVersion."""
    rdflib = pytest.importorskip("rdflib")

    def key(iri):
        return tuple(int(x) for x in str(iri).rsplit("/", 1)[1].split("."))

    for module, graph, ontology in live_modules():
        version = key(one(graph, ontology, rdflib.OWL.versionIRI))
        priors = sorted(graph.objects(ontology, rdflib.OWL.priorVersion), key=key)
        compatible = list(graph.objects(ontology, rdflib.OWL.backwardCompatibleWith))
        incompatible = list(graph.objects(ontology, rdflib.OWL.incompatibleWith))
        if not priors:
            assert not compatible and not incompatible, module
            continue
        expected = [priors[-1]]
        if key(priors[-1])[0] == version[0]:
            assert (compatible, incompatible) == (expected, []), module
        else:
            assert (compatible, incompatible) == ([], expected), module
