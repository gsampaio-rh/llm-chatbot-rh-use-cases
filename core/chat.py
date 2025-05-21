# core/chat.py


def build_prompt(user_input, profile, memory, enable_memory, support_state):
    messages = []

    # Phase-aware system prompt
    phase = support_state["status"]
    phase_prompts = {
        "intake": "You are collecting a support complaint. Ask what happened.",
        "verify_identity": "Politely ask the user to provide their full name and account number.",
        "summary": "Summarize the issue and ask the user to confirm all details.",
        "escalate_or_resolve": "Tell the user you're escalating the issue and provide next steps.",
        "closed": "Thank the user and close the conversation.",
    }
    if phase in phase_prompts:
        messages.append({"role": "system", "content": phase_prompts[phase]})

    # Inject user context if known
    if profile.get("name") and profile["name"] != "Guest":
        messages.append(
            {
                "role": "system",
                "content": (
                    f"The user is {profile['name']} from {profile['company']}.\n"
                    f"Their email is {profile['email']}."
                ),
            }
        )

    # Optional memory enhancements
    if enable_memory and profile["preferences"].get("memory_enabled"):
        if memory.get("last_topic"):
            messages.append(
                {
                    "role": "system",
                    "content": f"The user's last issue was: {memory['last_topic']}",
                }
            )

        if profile["preferences"]["tone"] != "neutral":
            messages.append(
                {
                    "role": "system",
                    "content": f"Use a {profile['preferences']['tone']} tone.",
                }
            )

        if memory["past_chats"]:
            full_memory = "\n".join([
                f"{msg['role'].capitalize()}: {msg['content']}"
                for msg in memory["past_chats"]
            ])
            messages.append({
                "role": "system",
                "content": f"Here is the user's last full support conversation:\n{full_memory}"
            })

    messages.append({"role": "user", "content": user_input})
    return messages
