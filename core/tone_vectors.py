# core/tone_vectors.py

from core.embedding import get_user_embedding

STYLE_PROMPTS = {
    "friendly": "Use a warm, friendly, human tone. Be polite and approachable.",
    "empathetic": "Acknowledge customer feelings. Respond with care and emotional support.",
    "formal": "Be professional and use clear, structured language. Avoid emojis or slang.",
    "concise": "Give short and direct answers. Avoid unnecessary detail.",
    "cheerful": "Use positive, enthusiastic tone. Add emojis if suitable.",
    "direct": "Skip pleasantries. Go straight to the point in a neutral tone.",
}

def compute_style_vectors():
    """Generate embeddings for each tone anchor."""
    return {tone: get_user_embedding(prompt) for tone, prompt in STYLE_PROMPTS.items()}
