# tabs/eval_tab.py

import json
import pandas as pd
import streamlit as st
from core.evaluation import load_test_cases, run_evaluation

def render():
    st.header("🧪 Model Evaluation")

    st.markdown(
        """
    - **Precision**: Of all words generated, how many were correct?
    - **Recall**: Of all correct words, how many were generated?
    - **F1**: Harmonic mean of precision and recall. Balances both.
    - **ROUGE-L / ROUGE-1 / ROUGE-2**: Overlap of n-grams (phrases) between prediction and reference.
    - **SacreBLEU**: Measures how close the generated response is to the reference, using a standard BLEU variant.
    - **Score**: Main score used (usually F1 or BLEU, depending on setup).
    - **CI Low / High**: Confidence Interval bounds — gives a sense of statistical certainty.
    """
    )

    if st.button("Run Evaluation"):
        with st.spinner("Evaluating"):
            test_data = load_test_cases()
            results = run_evaluation(test_data)

        st.success("✅ Evaluation complete.")

        for i, inst in enumerate(results):
            question = next((m["content"] for m in inst["source"] if m["role"] == "user"), "")
            predicted = inst.get("prediction", "")
            expected = inst.get("target", "")
            with st.expander(f"🧪 Example {i+1}: {question[:60]}..."):

                st.subheader(f"**🎯 Question:** {question}")

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**✅ Expected Answer**")
                    st.markdown(f"```text\n{expected}\n```")

                with col2:
                    st.markdown("**🤖 Model Prediction**")
                    st.markdown(f"```text\n{predicted}\n```")

                st.markdown("**📊 Evaluation Metrics**")
                score_df = pd.DataFrame([inst["score"]["instance"]])
                st.dataframe(score_df.style.format(precision=3), use_container_width=True)

        st.subheader("📊 Global Metrics")
        st.dataframe(results.global_scores.to_df())
