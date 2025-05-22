import json

def load_simulations(path="tests/simulated_conversations.json"):
    with open(path, "r") as f:
        return json.load(f)

def get_simulation_by_name(simulations, name):
    return next((s for s in simulations if s["name"] == name), None)
