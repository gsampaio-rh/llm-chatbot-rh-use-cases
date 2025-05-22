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
    if not os.path.exists(path):
        return {
            "profile": {
                "name": username.title(),
                "email": f"{username}@example.com",
                "company": "ACME Corp",
                "preferences": {"tone": "neutral", "memory_enabled": True},
            },
            "memory": {
                "sessions": [],  # Updated to hold full sessions
                "uploaded_docs": [],
                "last_topic": None,
            },
            "support_state": None,
        }
    with open(path, "r") as f:
        return json.load(f)

def save_user(username, data):
    with open(get_user_path(username), "w") as f:
        json.dump(data, f, indent=2)
