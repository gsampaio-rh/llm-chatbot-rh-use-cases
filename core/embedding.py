# core/embedding.py

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import ollama

def get_user_embedding(text: str, model="nomic-embed-text"):
    """Get an embedding vector for a given text using Ollama."""
    if not text.strip():
        return None

    try:
        result = ollama.embeddings(model=model, prompt=text)
        return np.array(result["embedding"])
    except Exception as e:
        print(f"[Embedding Error] {e}")
        return None

def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Compute cosine similarity between two vectors."""
    if vec1 is None or vec2 is None:
        return 0.0
    dot_product = np.dot(vec1, vec2)
    norm_a = np.linalg.norm(vec1)
    norm_b = np.linalg.norm(vec2)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot_product / (norm_a * norm_b)

def get_user_profile_text(profile, memory):
    """
    Combines manager notes + recent conversation into one text block.
    """
    texts = []

    notes = profile.get("manager_notes", "")
    if notes:
        texts.append(notes)

    # Get messages from last session
    if memory.get("sessions"):
        recent = memory["sessions"][-1].get("messages", [])
        dialogue = "\n".join(
            f"{m['role'].capitalize()}: {m['content']}" for m in recent[-6:]
        )
        texts.append(dialogue)

    return "\n".join(texts).strip()

def get_user_tone_scores(user_embedding, tone_vectors):
    """
    Compares a user vector to tone centroids.
    Returns sorted list of (tone, score).
    """
    scores = {
        tone: cosine_similarity(user_embedding, vec)
        for tone, vec in tone_vectors.items()
    }
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)

def get_dominant_tone(user_embedding, tone_vectors, threshold=0.55):
    scores = get_user_tone_scores(user_embedding, tone_vectors)
    top_tone, top_score = scores[0]
    return top_tone if top_score >= threshold else "neutral"
