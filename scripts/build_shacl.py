from linkml.generators.shaclgen import ShaclGenerator
from rdflib import RDFS
from rdflib.namespace import SH

SCHEMA = "src/schema/health_ri_test.yaml"
OUT = "generated/shapes.ttl"

g = ShaclGenerator(SCHEMA).as_graph()

# rdfs:Literal is not a real datatype of any value; keep only sh:nodeKind sh:Literal
for shape in list(g.subjects(SH.datatype, RDFS.Literal)):
    g.remove((shape, SH.datatype, RDFS.Literal))

# Optional: drop sh:order if your hand-written SHACL doesn't use it
# for s, o in list(g.subject_objects(SH.order)):
#     g.remove((s, SH.order, o))

g.serialize(OUT, format="turtle")
print(f"Wrote {OUT}")