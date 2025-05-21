# main.py
import os
import json
import datetime
import streamlit as st
import ollama

# --- Constants ---
OUTPUT_DIR = "llm_conversations"
SCENE_ID = "scene1"  # Update as we implement each scenario

# --- Setup ---
st.set_page_config(layout="wide", page_title="Frictionless Chatbot", page_icon="🤖")

# --- Load available models ---
try:
    OLLAMA_MODELS = ollama.list()["models"]
except Exception as e:
    st.warning("🛑 Please make sure Ollama is installed and running.")
    st.stop()

# --- Sidebar Configuration ---
st.sidebar.title("⚙️ Configuration")

# Model selection
model_names = [m["model"] for m in OLLAMA_MODELS]
selected_model = st.sidebar.selectbox("Model", model_names)

# Feature toggles
enable_memory = st.sidebar.checkbox("Enable Memory (future scene)", value=False)
enable_tone = st.sidebar.checkbox("Enable Brand Tone (future scene)", value=False)

# --- Unique chat history key per scene/model ---
chat_key = f"{SCENE_ID}_{selected_model}"

# --- Initialize session history ---
if chat_key not in st.session_state:
    st.session_state[chat_key] = []


# --- Render Previous Messages ---
def render_history(history_key):
    for msg in st.session_state[history_key]:
        role = msg["role"]
        avatar = "🧑‍🚀" if role == "user" else "🤖"
        with st.chat_message(role, avatar=avatar):
            st.markdown(msg["content"], unsafe_allow_html=True)


render_history(chat_key)

# --- Prompt Input ---
user_input = st.chat_input(f"Ask something to {selected_model}...")
if user_input:
    st.session_state[chat_key].append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍🚀"):
        st.markdown(user_input)

    def stream_response(model_name, chat_key):
        history = st.session_state[chat_key]
        messages = [{"role": msg["role"], "content": msg["content"]} for msg in history]
        stream = ollama.chat(model=model_name, messages=messages, stream=True)
        for chunk in stream:
            yield chunk["message"]["content"]

    # Stream response
    with st.chat_message("assistant", avatar="🤖"):
        chat_box = st.empty()
        full_response = chat_box.write_stream(stream_response(selected_model, chat_key))
        st.session_state[chat_key].append(
            {"role": "assistant", "content": full_response}
        )

# --- Sidebar: Clear & Save ---
if st.session_state[chat_key]:
    if st.sidebar.button("🧹 Clear Conversation"):
        st.session_state[chat_key] = []
        st.rerun()

    if st.sidebar.button("💾 Save Conversation"):
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{OUTPUT_DIR}/{timestamp}_{SCENE_ID}_{selected_model.replace(':', '-')}.json"
        with open(filename, "w") as f:
            json.dump(st.session_state[chat_key], f, indent=2)
        st.sidebar.success(f"Saved to {filename}")

# # main.py
# import streamlit as st
# from openai import OpenAI
# import os

# # --- Set Wide Layout ---
# st.set_page_config(layout="wide")

# # --- Connect to Ollama via OpenAI-compatible API ---
# client = OpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="ollama",  # Dummy key for compatibility
# )

# # --- Sidebar Config ---
# st.sidebar.title("⚙️ Configuration")
# selected_model = st.sidebar.selectbox(
#     "Model", ["llama3.2:3b", "llama3.1:8b", "mistral:7b", "custom-tech-llm"]
# )

# # --- App Title ---
# st.title("🤖 Frictionless Chatbot – Ollama-Powered (Streaming)")
# st.markdown("Chat with a local LLM served via Ollama.")

# # --- Initialize chat history ---
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # --- User Input ---
# prompt = st.chat_input("Say something...")
# if prompt:
#     st.session_state.chat_history.append({"role": "user", "content": prompt})

#     # Display user message
#     with st.chat_message("user", avatar="👤"):
#         st.markdown(prompt)

#     # Assistant streaming response
#     with st.chat_message("assistant", avatar="🤖"):
#         response_container = st.empty()
#         full_response = ""

#         try:
#             stream = client.chat.completions.create(
#                 model=selected_model,
#                 messages=[
#                     {"role": "system", "content": "You are a helpful assistant."},
#                     *st.session_state.chat_history,
#                 ],
#                 stream=True,
#             )

#             for chunk in stream:
#                 content = chunk.choices[0].delta.content or ""
#                 full_response += content
#                 response_container.markdown(full_response + "▌")

#         except Exception as e:
#             full_response = f"⚠️ Error: {e}"
#             response_container.markdown(full_response)

#         st.session_state.chat_history.append(
#             {"role": "assistant", "content": full_response}
#         )
#         response_container.markdown(full_response)

# # --- Render past chat if user reloads ---
# for msg in st.session_state.chat_history:
#     with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🤖"):
#         st.markdown(msg["content"])


# # --- Divider ---
# st.divider()

# --- Right Column: Configurable Chatbot ---
# with col2:
#     st.subheader("⚙️ Configurable Chatbot")
#     st.markdown(
#         "This version reflects future enhancements: model routing, memory, tone adaptation."
#     )

#     if "config_history" not in st.session_state:
#         st.session_state.config_history = []

#     prompt2 = st.chat_input("Message enhanced chatbot...", key="input_config")
#     if prompt2:
#         st.session_state.config_history.append(("user", prompt2))
#         response = f"[{selected_model}] Enhanced reply: {prompt2}"
#         st.session_state.config_history.append(("assistant", response))

#     # Display messages bottom-up
#     for role, msg in reversed(st.session_state.config_history):
#         with st.chat_message(role, avatar="👤" if role == "user" else "🤖"):
#             if role == "assistant" and msg.startswith("["):
#                 simulate_streaming_response(msg)
#             else:
#                 st.markdown(msg)
