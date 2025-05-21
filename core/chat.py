# core/chat.py

def build_prompt(user_input, profile, memory, enable_memory):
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
                    "content": f"Use a {profile['preferences']['tone']} tone.",
                }
            )

        if memory.get("uploaded_docs"):
            messages.append(
                {
                    "role": "system",
                    "content": f"User uploaded a note: {memory['uploaded_docs'][0]}",
                }
            )

        messages.extend(memory["past_chats"][-3:])

    messages.append({"role": "user", "content": user_input})
    return messages
