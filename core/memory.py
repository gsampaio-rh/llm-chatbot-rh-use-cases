# core/memory.py

def get_memory(user_data):
    return user_data.get("memory", {
        "past_chats": [],
        "uploaded_docs": [],
        "last_topic": None
    })

def update_memory(memory, user_input, full_response):
    memory["last_topic"] = user_input[:50]
    memory["past_chats"].append({"role": "user", "content": user_input})
    memory["past_chats"].append({"role": "assistant", "content": full_response})

def clear_memory(memory):
    memory["past_chats"] = []
    memory["last_topic"] = None
