# core/user.py
import os
import json

USER_DIR = "user_data"
os.makedirs(USER_DIR, exist_ok=True)

def list_users():
    return [f.split(".")[0] for f in os.listdir(USER_DIR) if f.endswith(".json")]

def get_user_path(username):
    return os.path.join(USER_DIR, f"{username}.json")

def load_user(username):
    path = get_user_path(username)

    # Default user structure
    default_user = {
        "profile": {
            "name": username.title(),
            "email": f"{username}@example.com",
            "company": "ACME Corp",
            "division": "Retail Banking",
            "manager_notes": "",
            "preferences": {
                "tone": "neutral",
                "memory_enabled": True,
            },
        },
        "memory": {
            "sessions": [],
            "uploaded_docs": [],
            "last_topic": None,
        },
        "support_state": None,
    }

    if not os.path.exists(path):
        return default_user

    with open(path, "r") as f:
        user_data = json.load(f)

    # Ensure new fields exist for backward compatibility
    profile = user_data.get("profile", {})
    profile.setdefault("division", "Retail Banking")
    profile.setdefault("manager_notes", "")
    profile.setdefault("preferences", {}).setdefault("tone", "neutral")
    profile["preferences"].setdefault("memory_enabled", True)

    user_data["profile"] = profile

    # Ensure memory structure is complete
    memory = user_data.get("memory", {})
    memory.setdefault("sessions", [])
    memory.setdefault("uploaded_docs", [])
    memory.setdefault("last_topic", None)

    user_data["memory"] = memory
    user_data.setdefault("support_state", None)

    return user_data

def save_user(username, data):
    with open(get_user_path(username), "w") as f:
        json.dump(data, f, indent=2)
