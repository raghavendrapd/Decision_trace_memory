from endee import Endee, Precision
from endee.exceptions import NotFoundException

client = Endee()

index_name = "decision_trace_memory"

# ---- CREATE INDEX IF IT DOESN'T EXIST ----
try:
    index = client.get_index(name=index_name)
    print("✅ Index already exists")
except NotFoundException:
    print("⚠️ Index not found. Creating index...")

    client.create_index(
        name=index_name,
        dimension=384,
        space_type="cosine",
        precision=Precision.INT8D
    )

    index = client.get_index(name=index_name)
    print("✅ Index created successfully")

# ---- UPSERT SAMPLE VECTOR ----
index.upsert([
    {
        "id": "trace_1",
        "vector": [0.1] * 384,
        "meta": {"decision": "Approve loan"}
    }
])

print("✅ Vector inserted")

# ---- QUERY ----
results = index.query(
    vector=[0.1] * 384,
    top_k=3
)

print("🔍 Results:")
for r in results:
    print(r["id"], r["similarity"])
