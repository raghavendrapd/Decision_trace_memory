from sentence_transformers import SentenceTransformer
from endee import Endee
from endee.exceptions import NotFoundException

# ------------------ INIT ------------------
model = SentenceTransformer("all-MiniLM-L6-v2")
client = Endee()

INDEX_NAME = "decision_trace_memory"

# ------------------ LOAD INDEX ------------------
try:
    index = client.get_index(name=INDEX_NAME)
except NotFoundException:
    raise RuntimeError("Index not found. Run ingest_decision.py first.")

# ------------------ NEW DECISION TO EVALUATE ------------------
new_decision = {
    "context": "Loan approval for applicant with medium credit score",
    "decision": "Considering approving the loan",
    "reasoning": "Applicant shows stable income recently"
}

# ------------------ BUILD QUERY TEXT ------------------
query_text = (
    f"Context: {new_decision['context']}. "
    f"Decision: {new_decision['decision']}. "
    f"Reasoning: {new_decision['reasoning']}."
)

query_vector = model.encode(query_text).tolist()

# ------------------ QUERY MEMORY ------------------
results = index.query(
    vector=query_vector,
    top_k=5,
    include_vectors=False
)

# ------------------ INSIGHT HELPERS ------------------
NEGATIVE_KEYWORDS = ["defaulted", "failed", "loss", "delay"]
POSITIVE_KEYWORDS = ["repaid", "success", "avoided", "completed"]

def classify_outcome(outcome_text: str) -> str:
    text = outcome_text.lower()
    if any(word in text for word in NEGATIVE_KEYWORDS):
        return "NEGATIVE"
    if any(word in text for word in POSITIVE_KEYWORDS):
        return "POSITIVE"
    return "UNKNOWN"

# ------------------ DISPLAY RESULTS + INSIGHTS ------------------
print("\n Decision Memory Recall & Insights\n")

warnings = 0
confirmations = 0

if not results:
    print("No similar decisions found.")
else:
    for r in results:
        if r["similarity"] < 0.2:
            continue

        meta = r.get("meta", {})
        outcome = meta.get("outcome", "")
        outcome_type = classify_outcome(outcome)

        print("────────────────────────────")
        print(f"Similarity : {round(r['similarity'], 3)}")
        print(f"Context    : {meta.get('context', 'N/A')}")
        print(f"Decision   : {meta.get('decision', 'N/A')}")
        print(f"Outcome    : {outcome}")

        if outcome_type == "NEGATIVE":
            print("  Insight : Similar past decisions led to negative outcomes.")
            warnings += 1
        elif outcome_type == "POSITIVE":
            print(" Insight : Similar past decisions had positive outcomes.")
            confirmations += 1
        else:
            print("  Insight : Outcome unclear.")

# ------------------ FINAL SUMMARY ------------------
print("\n Decision Summary")
print(f"  Negative precedents : {warnings}")
print(f" Positive precedents : {confirmations}")

if warnings > confirmations:
    print("\n Recommendation: Proceed with caution. Past outcomes suggest risk.")
elif confirmations > warnings:
    print("\n Recommendation: Past outcomes support this decision.")
else:
    print("\n Recommendation: Insufficient or mixed historical evidence.")
from sentence_transformers import SentenceTransformer
from endee import Endee
from endee.exceptions import NotFoundException

# -------- INIT --------
model = SentenceTransformer("all-MiniLM-L6-v2")
client = Endee()

INDEX_NAME = "decision_trace_memory"

# -------- LOAD INDEX --------
try:
    index = client.get_index(name=INDEX_NAME)
except NotFoundException:
    raise RuntimeError("Index not found. Run ingest_decision.py first.")

NEGATIVE_KEYWORDS = ["defaulted", "failed", "loss", "delay"]
POSITIVE_KEYWORDS = ["repaid", "success", "avoided", "completed"]

def classify_outcome(outcome: str) -> str:
    text = outcome.lower()
    if any(k in text for k in NEGATIVE_KEYWORDS):
        return "NEGATIVE"
    if any(k in text for k in POSITIVE_KEYWORDS):
        return "POSITIVE"
    return "UNKNOWN"

def recall_decisions(context: str, decision: str, reasoning: str):
    query_text = (
        f"Context: {context}. "
        f"Decision: {decision}. "
        f"Reasoning: {reasoning}."
    )

    query_vector = model.encode(query_text).tolist()

    results = index.query(
        vector=query_vector,
        top_k=5,
        include_vectors=False
    )

    recalled = []
    warnings = 0
    confirmations = 0

    for r in results:
        if r["similarity"] < 0.2:
            continue

        meta = r.get("meta", {})
        outcome = meta.get("outcome", "")
        outcome_type = classify_outcome(outcome)

        if outcome_type == "NEGATIVE":
            warnings += 1
        elif outcome_type == "POSITIVE":
            confirmations += 1

        recalled.append({
            "similarity": round(r["similarity"], 3),
            "context": meta.get("context", "N/A"),
            "decision": meta.get("decision", "N/A"),
            "reasoning": meta.get("reasoning", "N/A"),
            "outcome": outcome,
            "outcome_type": outcome_type
        })

    if warnings > confirmations:
        recommendation = "🚨 Proceed with caution. Past outcomes suggest risk."
    elif confirmations > warnings:
        recommendation = "🟢 Past outcomes support this decision."
    else:
        recommendation = "🟡 Insufficient or mixed historical evidence."

    return recalled, recommendation
