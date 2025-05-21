# core/chat.py


def build_prompt(user_input, profile, memory, enable_memory, support_state):
    messages = []

    phase = support_state["status"]

    # Inject support system prompt ONLY if a support phase is active
    if phase != "idle":
        support_stages_prompt = f"""
        You are a support assistant guiding a user through the following complaint process.

        STAGES:
        1. **intake** – Ask the user what their issue is.
        2. **verify_identity** – Ask for their full name and account number.
        3. **summary** – Summarize the issue and ask if everything is correct.
        4. **escalate_or_resolve** – Tell the user you're escalating or resolving their case.
        5. **closed** – Thank the user and close the conversation.

        CURRENT STAGE: **{phase.upper()}**

        To move to the next stage, these conditions must be met:
        - From `intake` → The user must mention a **complaint** or use a word like "**charged**".
        - From `verify_identity` → The user must mention both their **name** and **account** number.
        - From `summary` → The user must say "**yes**" to confirm the summary.
        - From `escalate_or_resolve` → Proceed automatically to `closed`.

        Only proceed when these conditions are clearly met in the user's message.
        """
        messages.append({"role": "system", "content": support_stages_prompt})

    # Add profile context if not a guest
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
            full_memory = "\n".join(
                [
                    f"{msg['role'].capitalize()}: {msg['content']}"
                    for msg in memory["past_chats"]
                ]
            )
            messages.append(
                {
                    "role": "system",
                    "content": f"Here is the user's last full support conversation:\n{full_memory}",
                }
            )

    messages.append({"role": "user", "content": user_input})
    return messages
