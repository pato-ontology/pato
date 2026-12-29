<!-- Thompson Axiomata LLC — Brent Alexander Thompson -->
# Phenotype and Trait Ontology (PATO): map and starter kit

![Architecture map](ontology-map.svg)

Arrows come from the ontology's own axioms, so the map shows what the files say. Source: PATO, repository release. Counts include terms imported from other ontologies.

## Load it

[Oxigraph](https://github.com/oxigraph/oxigraph) is a small, fast graph database. Run these from the repository root.

```bash
pip install pyoxigraph
python axiomata/explore.py pato.owl
```

`branches.rq` lists the largest class families. `relations.rq` lists the relations used most to connect classes. Edit them or write your own.

Made by Brent Alexander Thompson, [Thompson Axiomata LLC](https://thompsonaxiomata.com/). The ontology belongs to its authors and keeps its own license.
