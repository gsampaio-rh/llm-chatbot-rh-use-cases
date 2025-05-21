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
        first_token_time = None
        start_time = time.perf_counter()
        final_chunk_data = None

        for chunk in stream_response(selected_model):
            token = chunk["message"]["content"]
            if not first_token_time and token.strip():
                first_token_time = time.perf_counter()

            full_response += token
            chat_box.markdown(full_response + "▌")

            # Save final chunk (has metrics)
            if "done" in chunk and chunk["done"]:
                final_chunk_data = chunk

        chat_box.markdown(full_response)

        # Capture metrics
        ttft = (first_token_time - start_time) if first_token_time else None

        # Convert nanoseconds to seconds
        ns_to_s = lambda ns: round(ns / 1e9, 3)

        # Pull values from Ollama final chunk
        total_duration = ns_to_s(final_chunk_data.get("total_duration", 0))
        load_duration = ns_to_s(final_chunk_data.get("load_duration", 0))
        prompt_eval_duration = ns_to_s(final_chunk_data.get("prompt_eval_duration", 0))
        eval_duration = ns_to_s(final_chunk_data.get("eval_duration", 0))
        prompt_tokens = final_chunk_data.get("prompt_eval_count", 0)
        completion_tokens = final_chunk_data.get("eval_count", 0)
        tpot = eval_duration / max(completion_tokens, 1) if completion_tokens else None

        # Store with assistant message
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": full_response,
            "metrics": {
                "model": selected_model,
                "ttft": round(ttft, 3) if ttft else None,
                "total_duration": total_duration,
                "load_duration": load_duration,
                "prompt_eval_duration": prompt_eval_duration,
                "eval_duration": eval_duration,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "tpot": round(tpot, 3) if tpot else None,
            }
        })

        # Metrics display
        st.caption(
            f"🌀 Load Duration: `{load_duration}s` | ⏳ Total Duration: `{total_duration:.2f}s`"
        )
        st.caption(f"📥 Prompt Tokens: `{prompt_tokens}` | Prompt Eval Time: `{prompt_eval_duration}s`")
        st.caption(f"📤 Completion Tokens: `{completion_tokens}` – Eval Time: `{eval_duration}s`")
        st.caption(f"⏱️ Time to First Token: `{ttft:.2f}s` | ⚡ TPOT: `{tpot:.3f}s/token`")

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
