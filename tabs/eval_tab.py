# tabs/eval_tab.py

import json
import pandas as pd
import streamlit as st
from core.evaluation import load_test_cases, run_evaluation

def render():
    st.header("🧪 Model Evaluation")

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

            # st.markdown(f"### 🧪 Example {i+1} - \"{question}\"")
            # st.markdown(f"**🗨 Q:** {question}")
            # st.markdown(f"**✅ Expected:** {expected}")
            # st.markdown(f"**🤖 Predicted:** {predicted}")

            # st.dataframe(score_df.style.format(precision=3), use_container_width=True)

        st.subheader("📊 Global Metrics")
        st.dataframe(results.global_scores.to_df())
