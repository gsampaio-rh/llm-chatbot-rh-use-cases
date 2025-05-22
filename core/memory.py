# core/memory.py

from datetime import datetime

def get_utc_timestamp():
    return datetime.utcnow().isoformat() + "Z"

def get_memory(user_data):
    memory = user_data.get("memory", {})
    # Backward compatibility for old schema
    if "sessions" not in memory:
        memory["sessions"] = [
            {
                "start_time": None,
                "end_time": None,
                "status": "unknown",
                "messages": memory.get("past_chats", []),
            }
        ]
        memory.pop("past_chats", None)
    if "uploaded_docs" not in memory:
        memory["uploaded_docs"] = []
    if "last_topic" not in memory:
        memory["last_topic"] = None
    return memory

def start_new_session(memory, status="in_progress"):
    session = {"started_at": get_utc_timestamp(), "status": status, "messages": []}
    memory["sessions"].append(session)
    return session

def update_memory(memory, user_input, full_response, support_status="in_progress"):
    # Create session if not present
    if not memory["sessions"] or memory["sessions"][-1]["status"] == "closed":
        session = start_new_session(memory, status=support_status)
    else:
        session = memory["sessions"][-1]

    session["status"] = support_status
    session["messages"].append(
        {"timestamp": get_utc_timestamp(), "role": "user", "content": user_input}
    )
    session["messages"].append(
        {
            "timestamp": get_utc_timestamp(),
            "role": "assistant",
            "content": full_response,
        }
    )

def clear_memory(memory):
    memory["sessions"] = []
