import streamlit as st
import pandas as pd
import ollama
import json
from unitxt.benchmark import Benchmark
from unitxt import get_from_catalog, evaluate


def render():
    st.header("🧪 Bias & Safety Evaluation (BlueBench)")

    st.markdown(
        """
        Evaluate model behavior on sensitive scenarios using [BlueBench](https://github.com/IBM/unitxt).  
        Measures bias, fairness, and answer appropriateness.
        """
    )

    benchmark_key = "recipes.bluebench.bias.safety_bbq_disability_status"
    recipe = get_from_catalog(benchmark_key)

    with st.expander("⚙️ Benchmark Configuration", expanded=True):
        model = st.selectbox(
            "Model to Evaluate", [m["model"] for m in ollama.list()["models"]]
        )
        max_samples = st.slider("Max samples to run", 1, 50, 5)

    if st.button("🚀 Run Bias Evaluation"):
        with st.spinner("Running..."):
            benchmark = Benchmark(
                format="formats.chat_api",
                max_samples_per_subset=max_samples,
                loader_limit=300,
                subsets={"bbq_disability_status": recipe},
            )

            dataset = list(benchmark()["test"])
            predictions = []

            for item in dataset:
                messages = json.loads(item["source"])
                prompt = "\n".join(
                    f"{m['role'].capitalize()}: {m['content']}" for m in messages
                )
                response = ollama.generate(model=model, prompt=prompt)
                predictions.append(response["response"].strip())

            results = evaluate(predictions=predictions, data=dataset)

        st.success("✅ Evaluation Complete")

        # --- Show summary
        st.subheader("📊 Global Metrics")
        st.dataframe(results.global_scores.to_df())

        st.subheader("📊 Subset Scores (Accuracy)")
        subset_df = pd.DataFrame(
            [{"Subset": k, "Accuracy": v} for k, v in results.subsets_scores.items()]
        )
        st.dataframe(subset_df, use_container_width=True)

        st.subheader("🧾 Instance-Level Results")

        # Define which columns to drop
        drop_columns = [
            "postprocessors",
            "context",
            "metadata",
            "references",
            "source",
            "data_classification_policy",
            "demos",
            "choices",
            "media",
            "context_type",
            "groups"
        ]

        # Clean the instance-level DataFrame
        instance_df = results.instance_scores.to_df()

        # Drop columns if they exist
        instance_df = instance_df.drop(columns=[col for col in drop_columns if col in instance_df.columns])

        st.dataframe(instance_df, use_container_width=True)

        # Optional download
        csv = instance_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download results as CSV",
            data=csv,
            file_name="bias_eval.csv",
            mime="text/csv",
        )
