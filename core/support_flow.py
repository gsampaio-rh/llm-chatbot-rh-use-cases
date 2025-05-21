# core/support_flow.py

def init_support_case():
    return {"status": "intake", "case_info": {}}

def update_support_status(state, message):
    # optionally transition between stages
    return state
