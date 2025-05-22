import streamlit as st
import ollama
import time
import pandas as pd
from core.utils import calculate_metrics, METRIC_LABELS
from tests.compare_prompts import SUGGESTED_PROMPTS


def stream_model_response(model, prompt, system_prompt=None):
    response_text = ""
    response_box = st.empty()

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt.strip()})
    messages.append({"role": "user", "content": prompt})

    start_time = time.perf_counter()
    first_token_time = None
    final_chunk = None

    for chunk in ollama.chat(model=model, messages=messages, stream=True):
        token = chunk["message"]["content"]
        if not first_token_time and token.strip():
            first_token_time = time.perf_counter()
        response_text += token
        response_box.markdown(response_text + "▌")
        if chunk.get("done"):
            final_chunk = chunk

    response_box.markdown(response_text)
    metrics = calculate_metrics(start_time, first_token_time, final_chunk or {})
    return response_text, metrics


def render():
    st.header("⚖️ Compare Model Responses")

    # --- Get models
    try:
        model_names = [m["model"] for m in ollama.list()["models"]]
    except Exception:
        st.error("Ollama not running or models not available.")
        return

    with st.expander("📋 Load a Preset Scenario", expanded=True):
        selected_title = st.selectbox("Pick a scenario:", [p["title"] for p in SUGGESTED_PROMPTS])
        preset = next(p for p in SUGGESTED_PROMPTS if p["title"] == selected_title)

        st.markdown(f"**🧠 Prompt:** `{preset['prompt']}`")
        st.markdown(f"{preset['notes']}")

        if st.button("🔄 Load This Scenario"):
            st.session_state["compare_model_a"] = preset["model_a"]
            st.session_state["compare_model_b"] = preset["model_b"]
            st.session_state["system_prompt_a"] = preset.get("system_prompt_a")
            st.session_state["system_prompt_b"] = preset.get("system_prompt_b")

    col1, col2 = st.columns(2)

    with col1:
        model_a = st.selectbox("🔧 Model A", model_names, key="compare_model_a", index=model_names.index(st.session_state.get("compare_model_a", model_names[0])))
    with col2:
        model_b = st.selectbox("🔧 Model B", model_names, key="compare_model_b", index=model_names.index(st.session_state.get("compare_model_b", model_names[1])))

    response_container = st.container()
    metrics_container = st.container()
    input_container = st.container()

    with input_container:
        user_prompt = st.chat_input("Enter a prompt to compare both models")

    if user_prompt:
        st.session_state["compare_last_prompt"] = user_prompt

        with response_container:
            st.markdown("### 📝 Model Responses")
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**🅰️ {model_a}**")
                response_a, metrics_a = stream_model_response(model_a, user_prompt, system_prompt=st.session_state["system_prompt_a"])

            with col2:
                st.markdown(f"**🅱️ {model_b}**")
                response_b, metrics_b = stream_model_response(
                    model_b,
                    user_prompt,
                    system_prompt=st.session_state["system_prompt_b"],
                )

        # Combine metrics into a single DataFrame
        with metrics_container:
            st.divider()
            st.markdown("### 📊 Comparative Metrics")

            # Display-friendly table
            display_data = []
            for key, (label, unit) in METRIC_LABELS.items():
                value_a = metrics_a.get(key, "–")
                value_b = metrics_b.get(key, "–")
                display_data.append({
                    "🧪 Metric": f"{label} ({unit})",
                    f"🅰️ {model_a}": value_a,
                    f"🅱️ {model_b}": value_b,
                })

            df = pd.DataFrame(display_data)

            st.dataframe(df.set_index("🧪 Metric"), use_container_width=True)
