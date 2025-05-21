import os
import json
import time
import datetime
import streamlit as st
import ollama

# --- Constants ---
OUTPUT_DIR = "llm_conversations"

# --- Setup ---
st.set_page_config(layout="wide", page_title="Frictionless Chatbot", page_icon="🤖")
st.title("🤖 Frictionless Chatbot (Ollama-Powered)")
st.markdown("A prototype chatbot with local LLMs via Ollama.")

# --- Check Ollama Availability ---
try:
    OLLAMA_MODELS = ollama.list()["models"]
except Exception:
    st.warning("🛑 Ollama not running. Please start it and install at least one model.")
    st.stop()

# --- Sidebar Config ---
st.sidebar.title("⚙️ Configuration")

# Model selection
model_names = [m["model"] for m in OLLAMA_MODELS]
selected_model = st.sidebar.selectbox("Model", model_names)

# Feature toggles (scaffolding for future enhancements)
enable_memory = st.sidebar.checkbox("Enable Memory (coming soon)", value=False)
enable_tone = st.sidebar.checkbox("Enable Brand Tone (coming soon)", value=False)

# --- Chat History in Session ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Render Chat History ---
for msg in st.session_state.chat_history:
    avatar = "🧑‍🚀" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"], unsafe_allow_html=True)

# --- User Input ---
user_input = st.chat_input(f"Ask something to {selected_model}...")
if user_input:
    # Show user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍🚀"):
        st.markdown(user_input)

    # Stream assistant reply
    def stream_response(model_name):
        messages = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.chat_history
        ]
        return ollama.chat(model=model_name, messages=messages, stream=True)

    with st.chat_message("assistant", avatar="🤖"):
        chat_box = st.empty()
        full_response = ""
        token_count = 0

        start_time = time.perf_counter()

        for chunk in stream_response(selected_model):
            token = chunk["message"]["content"]
            full_response += token
            token_count += 1
            chat_box.markdown(full_response + "▌")

        end_time = time.perf_counter()
        elapsed = end_time - start_time
        tpot = elapsed / max(token_count, 1)

        chat_box.markdown(full_response)
        st.session_state.chat_history.append(
            {"role": "assistant", "content": full_response}
        )

        # Metrics display
        st.caption(
            f"⏱️ Total Time: {elapsed:.2f}s | 🧮 Tokens: {token_count} | 🕒 TPOT: {tpot:.3f}s/token"
        )


# --- Sidebar: Clear & Save ---
if st.session_state.chat_history:
    if st.sidebar.button("🧹 Clear Conversation"):
        st.session_state.chat_history = []
        st.rerun()

    if st.sidebar.button("💾 Save Conversation"):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{OUTPUT_DIR}/{timestamp}_{selected_model.replace(':', '-')}.json"
        with open(filename, "w") as f:
            json.dump(st.session_state.chat_history, f, indent=2)
        st.sidebar.success(f"Saved to {filename}")
