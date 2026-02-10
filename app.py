import streamlit as st
from recall_logic import recall_decisions

st.set_page_config(page_title="Decision Trace Memory Engine", layout="wide")

st.title("🧠 Decision Trace Memory Engine")
st.caption("Experience-aware AI using vector memory (Endee)")

st.divider()

# -------- INPUT SECTION --------
st.subheader("📝 New Decision")

context = st.text_area(
    "Decision Context",
    placeholder="Describe the situation and constraints..."
)

decision = st.text_input(
    "Decision Being Considered",
    placeholder="What action are you considering?"
)

reasoning = st.text_area(
    "Reasoning",
    placeholder="Why are you considering this decision?"
)

if st.button("🔍 Recall Similar Past Decisions"):
    if not context or not decision or not reasoning:
        st.warning("Please fill in all fields.")
    else:
        with st.spinner("Searching decision memory..."):
            recalled, recommendation = recall_decisions(
                context, decision, reasoning
            )

        st.divider()
        st.subheader("📚 Similar Past Decisions")

        if not recalled:
            st.info("No similar past decisions found.")
        else:
            for r in recalled:
                with st.container():
                    st.markdown(f"**Similarity:** {r['similarity']}")
                    st.markdown(f"**Context:** {r['context']}")
                    st.markdown(f"**Decision:** {r['decision']}")
                    st.markdown(f"**Outcome:** {r['outcome']}")

                    if r["outcome_type"] == "NEGATIVE":
                        st.error("⚠️ Negative outcome observed")
                    elif r["outcome_type"] == "POSITIVE":
                        st.success("✅ Positive outcome observed")
                    else:
                        st.info("ℹ️ Outcome unclear")

                    st.markdown("---")

        st.subheader("📊 Final Recommendation")
        st.write(recommendation)
