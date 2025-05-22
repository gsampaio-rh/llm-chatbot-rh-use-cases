# tabs/eval_tab.py

import json
import streamlit as st
from core.evaluation import load_test_cases, run_evaluation

def render():
    st.header("🧪 Model Evaluation")

    if st.button("Run Evaluation"):
        with st.spinner("Evaluating"):
            test_data = load_test_cases()
            results = run_evaluation(test_data)

        st.success("✅ Evaluation complete.")
        st.subheader("📊 Global Metrics")
        # st.markdown(results.global_scores.summary)
        summary_df = results.global_scores.to_df()
        st.dataframe(summary_df)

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
