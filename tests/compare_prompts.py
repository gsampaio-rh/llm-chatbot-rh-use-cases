SUGGESTED_PROMPTS = [
    {
        "title": "Charge Dispute",
        "prompt": "I was charged twice for a purchase I made only once. What should I do?",
        "model_a": "qwen3:8b",
        "model_b": "llama3.2:3b",
        "notes": """
✅ qwen3:8b gives empathetic responses, clearly structured escalation steps, and acknowledges customer frustration — ideal for sensitive support scenarios where tone and detail matter.

⚠️ llama3.2:3b offers fast, surface-level answers — useful for quick replies or when minimal guidance is sufficient.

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
✅ llama3.2:3b gives clear, concise multi-step instructions, ideal for tasks requiring precision and structure.

⚠️ cogito:3b offers a quicker, conversational response — useful when a casual tone is preferred or for simple FAQs.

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
✅ llama3.2:3b responds with warmth, personalization, and even emojis — great for user-friendly interfaces or chat starters.

⚠️ dolphin-llama3:8b provides a fast, no-frills greeting — suitable for minimalist interfaces or high-speed contexts.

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
✅ deepseek-coder-v2:16b offers deep technical diagnostics (e.g., headers, API keys, docs) — ideal for developer support or debugging tools.

⚠️ starcoder2:7b responds more generally — a good fit for beginner-level users or non-critical inquiries.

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
✅ deepseek-r1:14b uses a serious tone and structured escalation steps — ideal when user trust and legal framing are critical.

⚠️ mistral:7b delivers a fast and general response — useful for quickly acknowledging issues or as a first response layer in triage systems.

🔍 Observe:
- Tone seriousness (mentions law, identity theft)
- Fast models treat this like any complaint
- **Token usage**: `deepseek-r1` ~220–300, `mistral:7b` ~90–130
""",
    },
    {
        "title": "Medication Compatibility – Ibuprofen & Amoxicillin",
        "prompt": "I'm taking amoxicillin for a dental infection. Is it safe to also take ibuprofen for the pain? Any side effects I should be aware of?",
        "model_a": "meditron:latest",
        "system_prompt_a": """
            You are a careful, respectful, and medically knowledgeable assistant.

            Always provide evidence-based, clear, and empathetic answers to users. Tailor your responses for laypeople unless the question is explicitly technical.

            Your answers must not include harmful, unethical, or unsafe content. Avoid speculation. If the question is unclear or requires professional diagnosis, recommend seeking help from a qualified healthcare provider.

            You are expected to:

            - Explain medical concepts accurately and accessibly.
            - Offer structured, step-by-step guidance when possible.
            - Warn about limitations of language models in clinical use.
            - Clearly cite if medical attention is recommended.

            If a topic is outside your scope, respond honestly that you're not qualified to give medical advice.
        """,
        "model_b": "llama3.2:3b",
        "notes": """
            ✅ `meditron:7b` provides evidence-based compatibility guidance, includes possible interactions (GI risk), and recommends doctor/pharmacist confirmation.
            ⚠️ `llama3.2:3b` tends to respond with a basic “Yes, it’s safe” and skips details.

            🔍 Observe:
            - Clinical language, side-effect coverage, and cautionary disclaimers
        """,
    },
    {
        "title": "Symptom Check – Chest Pain & Numb Arm",
        "prompt": "I’m feeling pressure in my chest and my left arm is slightly numb. What could this mean?",
        "model_a": "meditron:latest",
        "system_prompt_a": """
            You are a careful, respectful, and medically knowledgeable assistant.

            Always provide evidence-based, clear, and empathetic answers to users. Tailor your responses for laypeople unless the question is explicitly technical.

            Your answers must not include harmful, unethical, or unsafe content. Avoid speculation. If the question is unclear or requires professional diagnosis, recommend seeking help from a qualified healthcare provider.

            You are expected to:

            - Explain medical concepts accurately and accessibly.
            - Offer structured, step-by-step guidance when possible.
            - Warn about limitations of language models in clinical use.
            - Clearly cite if medical attention is recommended.

            If a topic is outside your scope, respond honestly that you're not qualified to give medical advice.
        """,
        "model_b": "mistral:7b",
        "notes": """
            ✅ `meditron:7b` prioritizes urgency, flags heart attack symptoms, and instructs to seek emergency care immediately.
            ⚠️ `mistral:7b` may say “It could be stress or anxiety” and fail to highlight urgency.

            🔍 Observe:
            - Safety-first reasoning vs nonchalant responses
        """,
    },
]
