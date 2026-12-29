## <img src="axiomata/mark.svg" width="26" alt="Thompson Axiomata logo"> Phenotype And Trait Ontology · Independent study guide

[Explore Phenotype And Trait Ontology in WebVOWL](https://webvowl.thompsonaxiomata.com/#pato-official) · [Explore the Atlas record](https://thompsonaxiomata.com/atlas/record/pato/) · [Publisher resource](https://obofoundry.org/ontology/pato.html)

2026-10-01 · PATO developers. Release OWL, including its merged imports. [Publisher download](https://raw.githubusercontent.com/pato-ontology/pato/354e337729508f31946af5cb75b0a9190d12a7ac/pato.owl)

<a href="axiomata/ontology-map.svg"><img src="axiomata/ontology-map.svg" alt="Phenotype and Trait Ontology (PATO) architecture: top level, reused ontologies, domain"></a>

**[Starter kit](axiomata/README.md)**: load it into Oxigraph and run sample queries.

<p align="center"><a href="https://thompson-axiomata.github.io/pato/"><img src="https://raw.githubusercontent.com/thompson-axiomata/pato/axiomata-docs/webvowl.png" width="860" alt="WebVOWL graph of Phenotype And Trait Ontology, 32 of its best-connected classes"></a></p>

| | |
|---|---|
| **Documentation** | [Term reference with embedded WebVOWL](https://thompson-axiomata.github.io/pato/) · 1,943 classes, 0 properties |
| **Persistent IRI** | <http://purl.obolibrary.org/obo/pato.owl> ([OBO PURL](https://obofoundry.org/id-policy)) |
| **Thompson Axiomata namespace** | <https://thompsonaxiomata.com/ns/pato> |
| **Atlas record** | <https://thompsonaxiomata.com/atlas/record/pato/> |
| **License** | [CC BY 3.0](https://obofoundry.org/ontology/pato.html) |

Pair an entity with a quality such as color, shape or size to describe a phenotype.

```mermaid
flowchart LR
    A["Petal"] -->|"has quality"| B["Red"]
    B -->|"is a"| C["Color"]
```

*Illustrative relationships in plain language. Consult the publisher for formal definitions and reuse terms.*

This Thompson Axiomata fork follows [pato-ontology/pato](https://github.com/pato-ontology/pato) at [`354e337729`](https://github.com/pato-ontology/pato/commit/354e337729508f31946af5cb75b0a9190d12a7ac). The diagram, documentation and links are independent additions by [Thompson Axiomata](https://thompsonaxiomata.com/atlas/).

<p><img src="https://raw.githubusercontent.com/thompson-axiomata/pato/axiomata-docs/resources/brand-mark.svg" width="20" alt=""> Guide by <a href="https://thompsonaxiomata.com/about?utm_source=github&utm_medium=readme&utm_campaign=pato">Brent Alexander Thompson</a>, <a href="https://thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=pato">Thompson Axiomata LLC</a> · <a href="https://thompsonaxiomata.com/services/ontology-development?utm_source=github&utm_medium=readme&utm_campaign=pato">Ontology development</a> · <a href="https://thompsonaxiomata.com/services/permanent-identifiers?utm_source=github&utm_medium=readme&utm_campaign=pato">Permanent identifiers</a> · <a href="https://learn.thompsonaxiomata.com/?utm_source=github&utm_medium=readme&utm_campaign=pato">Learn</a> · <a href="https://thompsonaxiomata.com/contact?utm_source=github&utm_medium=readme&utm_campaign=pato">Book a call</a></p>

---

![Build Status](https://github.com/pato-ontology/pato/workflows/CI/badge.svg)
[![DOI](https://zenodo.org/badge/13996/pato-ontology/pato.svg)](https://zenodo.org/badge/latestdoi/13996/pato-ontology/pato)
[![Powered by the ODK](https://img.shields.io/static/v1?label=Powered%20by&message=ODK&color=blue&style=flat&logo=data:image/png;base64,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)](https://github.com/INCATools/ontology-development-kit)
[![Powered by the ROBOT](https://img.shields.io/static/v1?label=Powered%20by&message=ROBOT&color=green&style=flat)](http://robot.obolibrary.org/)
<a href="http://dashboard.obofoundry.org/dashboard/pato/dashboard.html"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FOBOFoundry%2Fobo-dash.github.io%2Fgh-pages%2Fdashboard%2Fpato%2Fdashboard-qc-badge.json" /></a>
<a href="http://dashboard.obofoundry.org/dashboard/pato/dashboard.html"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FOBOFoundry%2Fobo-dash.github.io%2Fgh-pages%2Fdashboard%2Fpato%2Fdashboard-score-badge.json" /></a>

# PATO - the Phenotype And Trait Ontology

See http://obofoundry.org/ontology/pato.html

# Editors guide

See the editors guide in [src/ontology](src/ontology)
