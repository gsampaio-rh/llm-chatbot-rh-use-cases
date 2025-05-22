# core/support_flow.py

def init_support_state():
    return {
        "status": "idle",
        "case_info": {
            "user_name": None,
            "account_number": None,
            "issue_description": None,
            "urgency": None,
        },
    }

def update_support_state(state, user_message):
    """
    Rule-based progression for banking support scenario.
    """
    message = user_message.lower()

    if state["status"] == "idle":
        state["status"] = "intake"

    elif state["status"] == "intake":
        if "charge" in message or "fraud" in message or "dispute" in message:
            state["case_info"]["issue_description"] = user_message
            state["status"] = "verify_identity"

    elif state["status"] == "verify_identity":
        if "name" in message and "account" in message:
            state["case_info"]["user_name"] = "John Doe"  # Placeholder
            state["case_info"]["account_number"] = "****1234"
            state["status"] = "summary"

    elif state["status"] == "summary":
        if "yes" in message or "correct" in message:
            state["status"] = "escalate_or_resolve"

    elif state["status"] == "escalate_or_resolve":
        state["status"] = "closed"

    return state
