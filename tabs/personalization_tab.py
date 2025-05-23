import streamlit as st
import numpy as np

from core.embedding import (
    get_user_profile_text,
    get_user_embedding,
    get_user_tone_scores,
    get_dominant_tone,
)
from core.tone_vectors import compute_style_vectors


@st.cache_data
def load_tone_vectors():
    return compute_style_vectors()


def render(profile, memory):
    st.header("🧬 Personalization Inspector")

    st.subheader("1. User Profile")
    st.json(profile, expanded=False)

    st.subheader("2. Recent Conversation")
    if memory.get("sessions"):
        recent_messages = memory["sessions"][-1].get("messages", [])[-6:]
        for msg in recent_messages:
            role = "🧍‍♂️ User" if msg["role"] == "user" else "🤖 Assistant"
            st.markdown(f"**{role}**: {msg['content']}")
    else:
        st.info("No conversation history available.")

    st.subheader("3. Embedding Input")
    combined_text = get_user_profile_text(profile, memory)
    st.text_area("Text for embedding generation", combined_text, height=200)

    if st.button("🔁 Recompute Embedding"):
        user_emb = get_user_embedding(combined_text)
        if user_emb is None:
            st.error("Failed to generate embedding.")
            return
        st.session_state["user_emb"] = user_emb
    else:
        user_emb = st.session_state.get("user_emb", None)

    if user_emb is not None:
        tone_vectors = load_tone_vectors()
        scores = get_user_tone_scores(user_emb, tone_vectors)
        dominant = get_dominant_tone(user_emb, tone_vectors)

        st.subheader("4. Tone Inference")
        st.success(f"**Inferred Tone:** `{dominant}`")

        st.bar_chart({tone: score for tone, score in scores})

        st.markdown("📊 Cosine similarity to each tone centroid (threshold = 0.55)")

        override = st.selectbox(
            "🎛️ Manual Tone Override", ["auto"] + list(tone_vectors.keys())
        )
        selected_tone = dominant if override == "auto" else override

        st.markdown(f"✏️ **Tone to Inject:** `{selected_tone}`")

        TONE_GUIDANCE = {
            "friendly": "Use a warm, friendly, human tone. Be polite and approachable.",
            "empathetic": "Acknowledge customer feelings. Respond with care and emotional support.",
            "formal": "Be professional and use clear, structured language. Avoid emojis or slang.",
            "concise": "Give short and direct answers. Avoid unnecessary detail.",
            "cheerful": "Use positive, enthusiastic tone. Add emojis if suitable.",
            "direct": "Skip pleasantries. Go straight to the point in a neutral tone.",
            "neutral": "Use a clear and neutral tone.",
        }

        st.subheader("5. System Prompt Preview")
        st.code(TONE_GUIDANCE.get(selected_tone, "Respond clearly and concisely."))

        with st.expander("🛠 Developer Debug"):
            st.write("Raw Similarity Scores:")
            st.dataframe(scores, use_container_width=True)
            st.text("User Embedding Vector (truncated):")
            st.text(str(np.round(user_emb[:20], 4)) + " ...")

    else:
        st.warning("Generate embedding first to see tone detection results.")
