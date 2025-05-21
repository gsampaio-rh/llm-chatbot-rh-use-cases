import os
import json
import time
import datetime
import streamlit as st
import ollama

# --- Constants ---
USER_DIR = "user_data"
OUTPUT_DIR = "llm_conversations"
os.makedirs(USER_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Setup Layout ---
st.set_page_config(layout="wide", page_title="Frictionless Chatbot", page_icon="🤖")
st.title("🤖 Frictionless Chatbot (Ollama-Powered)")
st.markdown("A prototype chatbot with memory and local LLMs via Ollama.")

# --- Session State Initialization ---
if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None

# --- Sidebar: Login / Guest / Logout ---
st.sidebar.title("🔐 User Session")
user_files = [f for f in os.listdir(USER_DIR) if f.endswith(".json")]
usernames = [os.path.splitext(f)[0] for f in user_files]

if st.session_state.logged_in_user:
    username = st.session_state.logged_in_user
    st.sidebar.markdown(f"✅ Logged in as **{username}**")
    if st.sidebar.button("🚪 Log out"):
        st.session_state.logged_in_user = None
        st.session_state.chat_history = []
        st.rerun()
else:
    login_options = ["(Continue as Guest)"] + usernames
    selected_user = st.sidebar.selectbox("Choose user to log in:", login_options)

    if st.sidebar.button("🔓 Start"):
        st.session_state.logged_in_user = (
            None if selected_user == "(Continue as Guest)" else selected_user
        )
        st.rerun()

# --- Load User Context (profile + memory) ---
if st.session_state.logged_in_user:
    username = st.session_state.logged_in_user
    user_file = f"{USER_DIR}/{username}.json"

    def load_user_data():
        if os.path.exists(user_file):
            with open(user_file, "r") as f:
                return json.load(f)
        return {
            "profile": {
                "name": username.title(),
                "email": f"{username}@example.com",
                "company": "ACME Corp",
                "preferences": {"tone": "neutral", "memory_enabled": True},
            },
            "memory": {"past_chats": [], "uploaded_docs": [], "last_topic": None},
        }

    def save_user_data(data):
        with open(user_file, "w") as f:
            json.dump(data, f, indent=2)

    user_data = load_user_data()
    profile = user_data["profile"]
    memory = user_data["memory"]

else:
    profile = {
        "name": "Guest",
        "email": "",
        "company": "Anonymous",
        "preferences": {"tone": "neutral", "memory_enabled": False},
    }
    memory = {"past_chats": [], "uploaded_docs": [], "last_topic": None}

# --- Sidebar Config ---
st.sidebar.title("⚙️ Configuration")
try:
    model_names = [m["model"] for m in ollama.list()["models"]]
except Exception:
    st.sidebar.warning("🛑 Ollama not running.")
    st.stop()

selected_model = st.sidebar.selectbox("Model", model_names)
enable_memory = st.sidebar.checkbox("Enable Memory", value=True)
enable_tone = st.sidebar.checkbox("Enable Brand Tone (future)", value=False)

# --- Sidebar Profile Info ---
if st.session_state.logged_in_user:
    with st.sidebar.expander("🧑 User Info"):
        st.markdown(f"**Name:** {profile['name']}")
        st.markdown(f"**Email:** {profile['email']}")
        st.markdown(f"**Company:** {profile['company']}")
        st.markdown(f"**Tone Preference:** {profile['preferences']['tone']}")
else:
    st.sidebar.markdown("🟢 **Guest mode:** no memory will be saved.")

# --- Init Chat History ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# --- Prompt Builder ---
def build_prompt(user_input):
    messages = []

    if enable_memory and profile["preferences"].get("memory_enabled"):
        if memory.get("last_topic"):
            messages.append(
                {
                    "role": "system",
                    "content": f"Previously, the user was discussing: {memory['last_topic']}",
                }
            )

        if profile["preferences"]["tone"] != "neutral":
            messages.append(
                {
                    "role": "system",
                    "content": f"Use a {profile['preferences']['tone']} tone in responses.",
                }
            )

        if memory.get("uploaded_docs"):
            messages.append(
                {
                    "role": "system",
                    "content": f"Relevant uploaded note: {memory['uploaded_docs'][0]}",
                }
            )

        for msg in memory["past_chats"][-3:]:
            messages.append(msg)

    messages.append({"role": "user", "content": user_input})
    return messages


# --- Display Chat History ---
for msg in st.session_state.chat_history:
    avatar = "🧑‍🚀" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"], unsafe_allow_html=True)

# --- Chat Input ---
user_input = st.chat_input(f"{profile['name']}, ask something to {selected_model}...")

if user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍🚀"):
        st.markdown(user_input)

    def stream_response(messages):
        return ollama.chat(model=selected_model, messages=messages, stream=True)

    with st.chat_message("assistant", avatar="🤖"):
        chat_box = st.empty()
        full_response = ""
        first_token_time = None
        start_time = time.perf_counter()
        final_chunk_data = None

        for chunk in stream_response(build_prompt(user_input)):
            token = chunk["message"]["content"]
            if not first_token_time and token.strip():
                first_token_time = time.perf_counter()
            full_response += token
            chat_box.markdown(full_response + "▌")
            if "done" in chunk and chunk["done"]:
                final_chunk_data = chunk

        chat_box.markdown(full_response)

        # Metrics
        ns_to_s = lambda ns: round(ns / 1e9, 3)
        ttft = (first_token_time - start_time) if first_token_time else None
        total_duration = ns_to_s(final_chunk_data.get("total_duration", 0))
        load_duration = ns_to_s(final_chunk_data.get("load_duration", 0))
        prompt_eval_duration = ns_to_s(final_chunk_data.get("prompt_eval_duration", 0))
        eval_duration = ns_to_s(final_chunk_data.get("eval_duration", 0))
        prompt_tokens = final_chunk_data.get("prompt_eval_count", 0)
        completion_tokens = final_chunk_data.get("eval_count", 0)
        tpot = eval_duration / max(completion_tokens, 1) if completion_tokens else None

        st.session_state.chat_history.append(
            {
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
                },
            }
        )

        # Display Metrics
        st.caption(
            f"🌀 Load Duration: `{load_duration}s` | ⏳ Total Duration: `{total_duration:.2f}s`"
        )
        st.caption(
            f"📥 Prompt Tokens: `{prompt_tokens}` | Prompt Eval Time: `{prompt_eval_duration}s`"
        )
        st.caption(
            f"📤 Completion Tokens: `{completion_tokens}` – Eval Time: `{eval_duration}s`"
        )
        st.caption(
            f"⏱️ Time to First Token: `{ttft:.2f}s` | ⚡ TPOT: `{tpot:.3f}s/token`"
        )

        # Save memory if logged in
        if (
            st.session_state.logged_in_user
            and enable_memory
            and profile["preferences"].get("memory_enabled")
        ):
            memory["last_topic"] = user_input[:50]
            memory["past_chats"].append({"role": "user", "content": user_input})
            memory["past_chats"].append({"role": "assistant", "content": full_response})
            save_user_data(user_data)

# --- Sidebar Chat Actions ---
if st.session_state.chat_history:
    if st.sidebar.button("🧹 Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

    if st.sidebar.button("💾 Save Chat"):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        fname = (
            f"{OUTPUT_DIR}/{timestamp}_{profile['name'].lower()}_{selected_model}.json"
        )
        with open(fname, "w") as f:
            json.dump(st.session_state.chat_history, f, indent=2)
        st.sidebar.success(f"Saved to {fname}")
