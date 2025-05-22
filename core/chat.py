# core/chat.py

import datetime

def build_prompt(user_input, profile, memory, enable_memory, support_state):
    messages = []

    phase = support_state["status"]

    # Define phase metadata
    phase_definitions = {
        "intake": {
            "name": "Intake",
            "next": "verify_identity",
            "instructions": (
                "Begin by asking the user to describe the issue they are experiencing.\n"
                "To proceed to the next step, listen for keywords like 'charge', 'fraud', or 'dispute'."
            ),
        },
        "verify_identity": {
            "name": "Verify Identity",
            "next": "summary",
            "instructions": (
                "Ask the user to provide their full name and account number.\n"
                "To proceed, ensure the response includes both 'name' and 'account'."
            ),
        },
        "summary": {
            "name": "Summary",
            "next": "escalate_or_resolve",
            "instructions": (
                "Summarize the user's issue based on earlier inputs.\n"
                "Ask them to confirm the summary is correct.\n"
                "Only proceed if they reply with 'yes' or 'correct'."
            ),
        },
        "escalate_or_resolve": {
            "name": "Escalate or Resolve",
            "next": "closed",
            "instructions": (
                "Inform the user that the issue is being escalated or resolved.\n"
                "Provide a friendly closing and ask if there's anything else you can help with."
            ),
        },
        "closed": {
            "name": "Closed",
            "next": None,
            "instructions": (
                "Let the user know the case is closed.\n"
                "Thank them and let them know they can reach out again if needed."
            ),
        },
    }

    # Build dynamic phase prompt
    phase_data = phase_definitions.get(phase, {})
    current_phase_name = phase_data.get("name", "Unknown")
    next_phase = phase_data.get("next", "N/A")
    instructions = phase_data.get("instructions", "")

    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    system_prompt = (
        f"You are a helpful banking support agent.\n"
        f"Date: {now_str}\n"
        f"---\n"
        f"**Current Phase**: {current_phase_name}\n"
        f"**Next Phase**: {next_phase}\n"
        f"---\n"
        f"{instructions}"
    )

    messages.append({"role": "system", "content": system_prompt})

    # Add user profile if known
    if profile.get("name") and profile["name"] != "Guest":
        messages.append(
            {
                "role": "system",
                "content": f"The user is {profile['name']} from {profile['company']}. Email: {profile['email']}.",
            }
        )

    # Memory and preferences
    if enable_memory:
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
                    "content": f"Use a {profile['preferences']['tone']} tone in replies.",
                }
            )

        if memory.get("sessions"):
            last_session = memory["sessions"][-1]
            session_messages = last_session.get("messages", [])
            start_time = last_session.get("start_time")
            end_time = last_session.get("end_time")

            if session_messages:
                full_session = "\n".join(
                    f"{m['role'].capitalize()}: {m['content']}" for m in session_messages
                )

                # Format session times for readability
                if start_time:
                    try:
                        start_str = datetime.datetime.fromisoformat(start_time).strftime("%Y-%m-%d %H:%M")
                    except:
                        start_str = start_time
                else:
                    start_str = "unknown time"

                system_message = (
                    f"Here is the user's last session from {start_str}:\n"
                    f"{full_session}"
                )

                messages.append({"role": "system", "content": system_message})

    # User message
    messages.append({"role": "user", "content": user_input})
    return messages
