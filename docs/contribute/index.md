# Contribute

Contributions to ADIRO are welcome — a new use case, a modelling suggestion, a correction, or a new domain ontology.

## Discussions vs. issues

- **[Discussions](https://github.com/BuroHappoldMachineLearning/ADIRO/discussions)** — open-ended: design notes, research write-ups, "should we model X this way?" questions, ideas not yet ready to act on.
- **[Issues](https://github.com/BuroHappoldMachineLearning/ADIRO/issues)** — a concrete, actionable change, tracked to completion. Start here once there's something to act on.

## How to propose a change

Open an issue before making a change, so the approach can be agreed and tracked against the relevant use cases first. Include:

- **What** you'd like to add or change, and **why** (ideally tied to a use case or competency question).
- Relevant AEC drawing examples, terms, or references.

Proposing a new [use case or competency question](../specification/use-cases/README.md) works the same way — raise a Discussion if it's still an open question, or an issue once it's concrete.

## Authoring rules

The [quality assessment](../specification/quality-assessment.md) runs OOPS! on every release. Three of its pitfalls came from
habits that are easy to repeat, and each is now a rule ([#493](https://github.com/BuroHappoldMachineLearning/ADIRO/issues/493)):

- **A deprecated term sits under the term that replaces it.** Link it with `rdfs:subClassOf` or `rdfs:subPropertyOf`, beside
  `dcterms:isReplacedBy`, never with `owl:equivalentClass` or `owl:equivalentProperty`. Data typed with the old IRI is then
  also typed with the new term. OOPS! reads the equivalence as a wrong equivalent class or property (P31, P27, both critical).
  A test enforces it.
- **A class named by one common word gets a qualified label when the word has a synonym among the other class names.** OOPS!
  compares the English labels of classes through WordNet synonyms and reports pairs not declared equivalent (P30): a fin and a
  louvre, a board and a table. A label such as "Facade Fin" says what the class is; the short name stays as
  `skos:altLabel`. Tag new labels `@en`: a tool that reads English labels skips an untagged one.
- **Every class an axiom uses is declared.** A superclass, the domain or range of a property and the type of an individual
  must each be declared a class in the suite; an external class (SKOS, PROV-O, GeoSPARQL) gets a local typing stub with
  `rdfs:isDefinedBy` its source, as `skos:Concept` has in `adiro_provenance`. OOPS! reports a class used but not declared as an
  untyped class (P34). A test enforces it.

## Contribution guides

- **[Adding a module](adding-ontologies.md)** — the steps a new module needs, and what fails without each.
- **[Data validation](data-validation.md)** — the SHACL rules that check a dataset (the individuals a pipeline extracts), which the ontology cannot state under the open-world assumption.
- **[Example images](example-images.md)** — how to add an image that shows a class or relationship: rights and privacy, size, where the file goes and what it is called.
- **[Build status badges](build-status.md)** — what each badge at the top of the README measures, what red means and what to do.
- **[Versioning](versioning/index.md)** — versioned/unversioned IRIs, version backups, and how to cut a new version.
- **[Design Decisions](../specification/design-decisions/index.md)** — the rationale behind key modelling choices (OWL restrictions, annotation properties, relationships).
