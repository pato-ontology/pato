# Thompson Axiomata LLC — Brent Alexander Thompson
"""Load ontology files into Oxigraph and run the sample queries.

pip install pyoxigraph
python axiomata/explore.py FILE [FILE ...]
"""
import sys
from pathlib import Path

import pyoxigraph as ox

FORMATS = {".ttl": ox.RdfFormat.TURTLE, ".nt": ox.RdfFormat.N_TRIPLES}

store = ox.Store()  # in memory; pass a folder name to keep it on disk
for file in sys.argv[1:] or sys.exit(__doc__):
    kind = FORMATS.get(Path(file).suffix, ox.RdfFormat.RDF_XML)
    store.bulk_load(path=file, format=kind, base_iri=Path(file).resolve().as_uri())
print(f"{len(store):,} triples loaded")

for query in sorted(Path(__file__).parent.glob("*.rq")):
    print(f"\n{query.stem}")
    for row in store.query(query.read_text(encoding="utf-8")):
        print("  " + "  ".join(str(getattr(term, "value", "")) for term in row))
