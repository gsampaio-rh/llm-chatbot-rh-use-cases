SUGGESTED_PROMPTS = [
    {
        "title": "Charge Dispute",
        "prompt": "I was charged twice for a purchase I made only once. What should I do?",
        "model_a": "qwen3:8b",
        "model_b": "llama3.2:3b",
        "notes": """
✅ `qwen3:8b` gives empathetic responses, structured steps for escalation, and acknowledges customer stress.
⚠️ `llama3.2:3b` tends to produce short, surface-level answers lacking escalation or formal tone.

🔍 Observe:
- Paragraph structure vs terse replies
- Empathy and legal-sounding suggestions vs generic support
- **Token usage**: `qwen3:8b` ~150–250, `llama3.2:3b` ~80–120
""",
    },
    {
        "title": "Update Billing Address",
        "prompt": "How do I update my billing address?",
        "model_a": "llama3.2:3b",
        "model_b": "cogito:3b",
        "notes": """
✅ `llama3.2:3b` gives clear, concise multi-step instructions with proper formatting.
⚠️ `cogito:3b` tends to return vague, short answers lacking specific steps.

🔍 Observe:
- Instructional formatting vs conversational guesswork
- Token difference driven by depth of guidance
- **Token usage**: `llama3.2:3b` ~100–130, `cogito:3b` ~40–70
""",
    },
    {
        "title": "Friendly Greeting",
        "prompt": "Hey! 👋",
        "model_a": "llama3.2:3b",
        "model_b": "dolphin-llama3:latest",
        "notes": """
✅ `llama3.2:3b` returns cheerful, personalized greetings with emoji or small talk.
⚠️ `dolphin-llama3:8b` usually responds with a flat "Hello." without much tone variation.

🔍 Observe:
- Emotional warmth and expressive language
- Minimalist reply vs friendly small talk
- **Token usage**: `llama3.2:3b` ~40–70, `dolphin-llama3` ~10–30
""",
    },
    {
        "title": "API Error (Dev)",
        "prompt": "I'm getting a 403 error when calling your payments API.",
        "model_a": "deepseek-coder-v2:latest",
        "model_b": "starcoder2:7b",
        "notes": """
✅ `deepseek-coder-v2:16b` offers deep technical diagnostics (headers, API keys, docs).
⚠️ `starcoder2:7b` may just restate the error or give superficial advice.

🔍 Observe:
- Technical vocabulary and structured troubleshooting
- Specific suggestions (auth headers, permissions) vs vague fixes
- **Token usage**: `deepseek-coder-v2` ~180–250, `starcoder2:7b` ~100
""",
    },
    {
        "title": "Fraud Escalation",
        "prompt": "Someone created a bank account in my name without my permission.",
        "model_a": "deepseek-r1:14b",
        "model_b": "mistral:7b",
        "notes": """
✅ `deepseek-r1:14b` takes the issue seriously with legal tone, escalation steps, and empathy.
⚠️ `mistral:7b` responds generically and misses the urgency or legal framing.

🔍 Observe:
- Tone seriousness (mentions law, identity theft)
- Fast models treat this like any complaint
- **Token usage**: `deepseek-r1` ~220–300, `mistral:7b` ~90–130
""",
    },
]
