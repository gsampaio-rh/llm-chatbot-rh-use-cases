import streamlit as st
import ollama
import time

def stream_model_response(model, prompt):
    response_text = ""
    full_chunks = []
    response_box = st.empty()
    start = time.perf_counter()
    first_token_time = None

    for chunk in ollama.chat(
        model=model, messages=[{"role": "user", "content": prompt}], stream=True
    ):
        token = chunk["message"]["content"]
        if not first_token_time and token.strip():
            first_token_time = time.perf_counter()
        response_text += token
        response_box.markdown(response_text + "▌")
        if "done" in chunk and chunk["done"]:
            break
    response_box.markdown(response_text)
    return response_text

def render():
    st.header("⚖️ Compare Model Responses")

    # --- Get models
    try:
        model_names = [m["model"] for m in ollama.list()["models"]]
    except Exception:
        st.error("Ollama not running or models not available.")
        return

    col1, col2 = st.columns(2)
    with col1:
        model_a = st.selectbox("🔧 Model A", model_names, key="compare_model_a")
    with col2:
        model_b = st.selectbox("🔧 Model B", model_names, key="compare_model_b")

    # --- Layout containers
    response_container = st.container()
    input_container = st.container()

    with input_container:
        user_prompt = st.chat_input("Enter a prompt to compare both models")

    if user_prompt:
        st.session_state["compare_last_prompt"] = user_prompt

        with response_container:
            st.markdown("### 📝 Responses")

            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**🅰️ {model_a}**")
                response_a = stream_model_response(model_a, user_prompt)

            with col2:
                st.markdown(f"**🅱️ {model_b}**")
                response_b = stream_model_response(model_b, user_prompt)