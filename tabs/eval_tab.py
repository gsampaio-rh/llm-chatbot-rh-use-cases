# tabs/eval_tab.py

import streamlit as st
from core.evaluation import load_test_cases, run_evaluation

def render():
    st.header("🧪 Model Evaluation")

    if st.button("Run Evaluation"):
        test_data = load_test_cases()
        results = run_evaluation(test_data)

        st.success("✅ Evaluation complete.")
        st.subheader("📊 Global Metrics")
        st.json(results.global_scores.summary)

        st.subheader("🧾 Per Example")
        for i, inst in enumerate(results):
            question = next(
                (m["content"] for m in inst["source"] if m["role"] == "user"), ""
            )
            st.markdown(f"**Example {i+1}**")
            st.markdown(f"**Q:** {question}")
            st.markdown(f"**Prediction:** {inst.get('prediction')}")
            st.markdown(f"**Answer:** {inst.get('target')}")
            st.json(inst["score"]["instance"])
