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
    Dummy rule-based transition. Ideally this would be LLM-assisted.
    """
    if state["status"] == "idle":
        state["status"] = "intake"

    if state["status"] == "intake":
        if "charge" in user_message.lower():
            state["case_info"]["issue_description"] = user_message
            state["status"] = "verify_identity"

    elif state["status"] == "verify_identity":
        if "name" in user_message.lower() and "account" in user_message.lower():
            state["case_info"]["user_name"] = "John Doe"
            state["case_info"]["account_number"] = "****1234"
            state["status"] = "summary"

    elif state["status"] == "summary":
        if "yes" in user_message.lower():
            state["status"] = "escalate_or_resolve"

    elif state["status"] == "escalate_or_resolve":
        state["status"] = "closed"

    return state
