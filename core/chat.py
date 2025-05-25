import datetime
from core.embedding import (
    get_user_profile_text,
    get_user_embedding,
    get_user_tone_scores,
    get_dominant_tone,
)
from core.tone_vectors import compute_style_vectors

def build_prompt(
    user_input, profile, memory, enable_memory, support_state, fine_tune_enabled
):
    messages = []

    # 1. Global system declaration
    messages.append({"role": "system", "content": build_global_context()})

    # 2. Logged-in user info
    if profile.get("name") and profile["name"] != "Guest":
        messages.append(
            {"role": "system", "content": build_user_profile_context(profile)}
        )

    # 3. Memory context
    if enable_memory:
        messages.extend(build_memory_context(profile, memory))

    # 4. Phase-specific prompt
    if support_state.get("status") != "idle":
        messages.append(
            {"role": "system", "content": build_phase_context(support_state)}
        )

    # 5. Optional fine-tuning (e.g., manager notes, division)
    if fine_tune_enabled:
        messages.append(
            {"role": "system", "content": build_finetune_context(profile, memory)}
        )

    # Final user input
    messages.append({"role": "user", "content": user_input})

    return messages

def build_global_context():
    return "You are a helpful banking support agent."

def build_user_profile_context(profile):
    return (
        f"The user is {profile['name']} from {profile['company']}.\n"
        f"Email: {profile['email']}."
    )

def build_memory_context(profile, memory):
    context = []

    if memory.get("last_topic"):
        context.append(
            {"role": "system", "content": f"Last issue: {memory['last_topic']}"}
        )

    last_session = memory.get("sessions", [])[-1] if memory.get("sessions") else None
    if last_session and last_session.get("messages"):
        timestamp = last_session.get("start_time", "unknown time")
        try:
            timestamp = datetime.datetime.fromisoformat(timestamp).strftime(
                "%Y-%m-%d %H:%M"
            )
        except:
            pass

        transcript = "\n".join(
            f"{m['role'].capitalize()}: {m['content']}"
            for m in last_session["messages"]
        )
        context.append(
            {
                "role": "system",
                "content": f"Here is the user's last session from {timestamp}:\n{transcript}",
            }
        )

    return context

def build_phase_context(support_state):
    phase_definitions = {
        "intake": {
            "name": "Intake",
            "next": "verify_identity",
            "instructions": (
                "Begin by asking the user to describe the issue they are experiencing.\n"
                "To proceed to the next step, listen for keywords like 'charge', 'fraud', or 'dispute'."
            ),
        },
        "verify_identity": {
            "name": "Verify Identity",
            "next": "summary",
            "instructions": (
                "Ask the user to provide their full name and account number.\n"
                "To proceed, ensure the response includes both 'name' and 'account'."
            ),
        },
        "summary": {
            "name": "Summary",
            "next": "escalate_or_resolve",
            "instructions": (
                "Summarize the user's issue based on earlier inputs.\n"
                "Ask them to confirm the summary is correct.\n"
                "Only proceed if they reply with 'yes' or 'correct'."
            ),
        },
        "escalate_or_resolve": {
            "name": "Escalate or Resolve",
            "next": "closed",
            "instructions": (
                "Inform the user that the issue is being escalated or resolved.\n"
                "Provide a friendly closing and ask if there's anything else you can help with."
            ),
        },
        "closed": {
            "name": "Closed",
            "next": None,
            "instructions": (
                "Let the user know the case is closed.\n"
                "Thank them and let them know they can reach out again if needed."
            ),
        },
    }

    phase = support_state.get("status", "idle")
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    phase_data = phase_definitions.get(
        phase,
        {
            "name": "Unknown",
            "next": "N/A",
            "instructions": "No instructions available.",
        },
    )

    return (
        f"Date: {now}\n"
        f"---\n"
        f"**Current Phase**: {phase_data['name']}\n"
        f"**Next Phase**: {phase_data['next']}\n"
        f"---\n"
        f"{phase_data['instructions']}"
    )


def build_finetune_context(profile, memory):
    division = profile.get("division", "")
    notes = profile.get("manager_notes", "")

    # Combined text: manager notes + recent chat
    combined_text = get_user_profile_text(profile, memory)
    user_emb = get_user_embedding(combined_text)

    if user_emb is None:
        tone = "neutral"
    else:
        tone_vectors = compute_style_vectors()
        tone = get_dominant_tone(user_emb, tone_vectors)

    return (
        f"This customer is part of the {division} division.\n"
        f"Use a {tone} tone in replies.\n"
        f"Manager notes: {notes}"
    )
