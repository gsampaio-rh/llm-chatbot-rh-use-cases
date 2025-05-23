# app.py

import os
import time
import json
import datetime
import streamlit as st
import ollama

from core.chat import build_prompt
from core.user import list_users, load_user, save_user
from core.memory import get_memory, update_memory, clear_memory
from core.utils import ns_to_s, calculate_metrics
from core.support_flow import init_support_state, update_support_state
from core.simulation import load_simulations
from tabs import eval_tab, comparison_tab, bias_tab, personalization_tab

# --- Constants ---
OUTPUT_DIR = "llm_conversations"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Setup Layout ---
st.set_page_config(layout="wide", page_title="Support Chatbot", page_icon="🤖")
st.title("🤖 Chatbot")

# --- Session State Init ---
if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None
if "support_state" not in st.session_state:
    st.session_state.support_state = init_support_state()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Sidebar Login ---
st.sidebar.title("🔐 User Session")
usernames = list_users()

if st.session_state.logged_in_user:
    username = st.session_state.logged_in_user
    st.sidebar.markdown(f"✅ Logged in as **{username}**")
    if st.sidebar.button("🚪 Log out"):
        st.session_state.logged_in_user = None
        st.session_state.chat_history = []
        st.session_state.support_state = init_support_state()
        st.rerun()
else:
    login_options = ["(Continue as Guest)"] + usernames
    selected_user = st.sidebar.selectbox("Choose user to log in:", login_options)
    if st.sidebar.button("🔓 Start"):
        st.session_state.logged_in_user = (
            None if selected_user == "(Continue as Guest)" else selected_user
        )
        st.rerun()

# --- Load Profile ---
if st.session_state.logged_in_user:
    username = st.session_state.logged_in_user
    user_data = load_user(username)
    profile = user_data["profile"]
    memory = get_memory(user_data)
else:
    profile = {
        "name": "Guest",
        "email": "",
        "company": "Anonymous",
        "preferences": {"tone": "neutral", "memory_enabled": False},
    }
    memory = {"sessions": [], "uploaded_docs": [], "last_topic": None}

# --- Sidebar Config ---
st.sidebar.title("⚙️ Configuration")
default_model = "llama3.2:3b"

try:
    model_names = [m["model"] for m in ollama.list()["models"]]
except Exception:
    st.sidebar.warning("🛑 Ollama not running.")
    st.stop()

# Fall back to index 0 if default not available
default_index = model_names.index(default_model) if default_model in model_names else 0

selected_model = st.sidebar.selectbox("Model", model_names, index=default_index)
enable_memory = st.sidebar.checkbox("Enable Memory")
fine_tune_enabled = st.sidebar.checkbox("🎛️ Enable Fine-Tuned Behavior")

if st.session_state.logged_in_user:
    with st.sidebar.expander("🧑‍💼 User Info"):
        st.markdown(f"**Name:** {profile['name']}")
        st.markdown(f"**Email:** {profile['email']}")
        st.markdown(f"**Company:** {profile['company']}")
        st.markdown(f"**Tone Preference:** {profile['preferences']['tone']}")
else:
    st.sidebar.markdown("🟢 **Guest mode:** no memory will be saved.")

if st.session_state.logged_in_user and memory.get("sessions"):
    with st.sidebar.expander("📚 Conversation History", expanded=False):
        if st.button("🗑 Clear History", key="clear_history_btn"):
            clear_memory(memory)
            user_data["memory"] = memory
            save_user(username, user_data)
            st.success("Conversation history cleared.")
            st.rerun()

        st.markdown("**Previous Session:**")
        latest_session = memory["sessions"][-1]
        for msg in latest_session["messages"]:
            icon = "🧍" if msg["role"] == "user" else "🤖"
            st.markdown(f"{icon} `{msg['timestamp']}` - {msg['content']}")

# --- Tabs ---
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["💬 Chat", "🧪 Evaluation", "⚖️ Compare Models", "🧭 Bias", "🧬 Personalization"]
)

with tab5:
    personalization_tab.render(profile, memory)

with tab4:
    bias_tab.render()

with tab3:
    comparison_tab.render()

with tab1:
    # --- Auto-start Support Case ---
    if st.session_state.support_state["status"] == "idle":
        if st.button("🎫 Start Support Case"):
            st.session_state.support_state = init_support_state()
            st.session_state.support_state["status"] = "intake"
            st.session_state.chat_history = []
            st.session_state.chat_input_trigger = "I need help with a support issue."

    # --- Chat UI ---
    chat_container = st.container()  # Top container for history
    input_container = st.container()  # Bottom container for input

    with st.expander("📋 Simulation Script Viewer", expanded=False):
        simulations = load_simulations()
        options = [sim["name"] for sim in simulations]
        selected = st.selectbox("Select Scenario", options)

        sim = next((s for s in simulations if s["name"] == selected), None)
        if sim:
            for i, step in enumerate(sim["steps"], 1):
                st.markdown(f"**Step {i}:** `{step}`")

        # Chat history goes in top container
        with chat_container:
            # --- Chat History Display ---
            for msg in st.session_state.chat_history:
                avatar = "🧍‍♂️" if msg["role"] == "user" else "🤖"
                with st.chat_message(msg["role"], avatar=avatar):
                    st.markdown(msg["content"], unsafe_allow_html=True)

    with input_container:
        # --- Chat Input ---
        user_input = st.chat_input(f"{profile['name']}, ask something to {selected_model}...")

        if "chat_input_trigger" in st.session_state:
            user_input = st.session_state.chat_input_trigger
            del st.session_state.chat_input_trigger

    with chat_container:
        if user_input:
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            with st.chat_message("user", avatar="🧍‍♂️"):
                st.markdown(user_input)

            # --- Conditionally update support state ---
            if st.session_state.support_state["status"] != "idle":
                st.session_state.support_state = update_support_state(
                    st.session_state.support_state, user_input
                )

            messages = build_prompt(
                user_input,
                profile,
                memory,
                enable_memory,
                st.session_state.support_state,
                fine_tune_enabled,
            )

            with st.expander("🔍 System Prompt Injected"):
                for msg in messages:
                    if msg["role"] == "system":
                        st.markdown(f"```\n{msg['content']}\n```")
            def stream_response():
                return ollama.chat(model=selected_model, messages=messages, stream=True)

            with st.chat_message("assistant", avatar="🤖"):
                chat_box = st.empty()
                full_response = ""
                first_token_time = None
                start_time = time.perf_counter()
                final_chunk_data = None

                for chunk in stream_response():
                    token = chunk["message"]["content"]
                    if not first_token_time and token.strip():
                        first_token_time = time.perf_counter()
                    full_response += token
                    chat_box.markdown(full_response + "▌")
                    if "done" in chunk and chunk["done"]:
                        final_chunk_data = chunk

                chat_box.markdown(full_response)

                metrics = calculate_metrics(start_time, first_token_time, final_chunk_data)

                st.session_state.chat_history.append(
                    {"role": "assistant", "content": full_response, "metrics": metrics}
                )

                status = st.session_state.support_state.get("status", "idle")

                if status == "closed":
                    st.caption(f"📟 Support Status: `{status}` | ✅ Case closed")
                elif status != "idle":
                    st.caption(f"📟 Support Status: `{status}` | 🧾 Support case in progress")
                else:
                    st.caption(f"📟 Support Status: `{status}` | No support case started.")

                # --- Display Metrics Formatted ---
                st.caption(
                    f"🌀 Load Duration: `{metrics['load_duration']}s` | ⏳ Total Duration: `{metrics['total_duration']:.2f}s`"
                )
                st.caption(
                    f"📅 Prompt Tokens: `{metrics['prompt_tokens']}` | Prompt Eval Time: `{metrics['prompt_eval_duration']}s`"
                )
                st.caption(
                    f"📤 Completion Tokens: `{metrics['completion_tokens']}` – Eval Time: `{metrics['eval_duration']}s`"
                )
                st.caption(
                    f"⏱️ Time to First Token: `{metrics['ttft']:.2f}s` | ⚡ TPOT: `{metrics['tpot']:.3f}s/token`"
                )

                if (
                    st.session_state.logged_in_user
                    and enable_memory
                ):
                    update_memory(
                        memory,
                        user_input,
                        full_response,
                        support_status=st.session_state.support_state["status"],
                    )

                    user_data["memory"] = memory
                    save_user(username, user_data)

    # --- Sidebar Save ---
    if st.session_state.chat_history:
        if st.sidebar.button("🧹 Clear Chat"):
            st.session_state.chat_history = []
            st.session_state.support_state = init_support_state()
            st.rerun()
        if st.sidebar.button("📂 Save Chat"):
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            fname = (
                f"{OUTPUT_DIR}/{timestamp}_{profile['name'].lower()}_{selected_model}.json"
            )
            with open(fname, "w") as f:
                json.dump(st.session_state.chat_history, f, indent=2)
            st.sidebar.success(f"Saved to {fname}")

with tab2:
    eval_tab.render()
