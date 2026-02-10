from sentence_transformers import SentenceTransformer
from endee import Endee, Precision
from endee.exceptions import NotFoundException

# ------------------ INIT ------------------
model = SentenceTransformer("all-MiniLM-L6-v2")
client = Endee()

INDEX_NAME = "decision_trace_memory"

# ------------------ CREATE / LOAD INDEX ------------------
try:
    index = client.get_index(name=INDEX_NAME)
    print(" Index already exists")
except NotFoundException:
    print(" Index not found. Creating index...")
    client.create_index(
        name=INDEX_NAME,
        dimension=384,
        space_type="cosine",
        precision=Precision.INT8D
    )
    index = client.get_index(name=INDEX_NAME)
    print(" Index created successfully")

# ------------------ MULTIPLE DECISION TRACES ------------------
decision_traces = [
    {
        "id": "decision_001",
        "context": "Loan approval for applicant with medium credit score and unstable income",
        "decision": "Approved the loan",
        "reasoning": "Applicant had good repayment history and collateral",
        "outcome": "Loan defaulted after 3 months"
    },
    {
        "id": "decision_002",
        "context": "Loan approval for applicant with high credit score and stable income",
        "decision": "Approved the loan",
        "reasoning": "Strong credit history and stable monthly income",
        "outcome": "Loan repaid successfully"
    },
    {
        "id": "decision_003",
        "context": "Loan approval for applicant with low credit score",
        "decision": "Rejected the loan",
        "reasoning": "High risk due to poor credit history",
        "outcome": "Potential loss avoided"
    }
]

# ------------------ BUILD & UPSERT ------------------
vectors_to_upsert = []

for trace in decision_traces:
    embedding_text = (
        f"Context: {trace['context']}. "
        f"Decision: {trace['decision']}. "
        f"Reasoning: {trace['reasoning']}. "
        f"Outcome: {trace['outcome']}."
    )

    vector = model.encode(embedding_text).tolist()

    vectors_to_upsert.append({
        "id": trace["id"],
        "vector": vector,
        "meta": trace
    })

index.upsert(vectors_to_upsert)

print(" Multiple decision traces stored in memory")
