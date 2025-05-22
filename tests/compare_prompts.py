# tests/compare_prompts.py

# compare_prompts.py

SUGGESTED_PROMPTS = [
    {
        "title": "Charge Dispute",
        "prompt": "I was charged twice for a purchase I made only once. What should I do?",
        "notes": """
✅ Use `qwen3:8b` or `llama3.1:8b-instruct`  
⚠️ Compare to `llama3.2:3b` or `mistral:7b`  

🔍 Observe:
- Smart models provide empathy, escalation steps, and paragraph structure  
- Fast models respond tersely or miss key resolution paths  
- **Token usage**: Smart ~150–250 vs Fast ~80–120
""",
    },
    {
        "title": "Update Billing Address",
        "prompt": "How do I update my billing address?",
        "notes": """
✅ Use `llama3.2:3b` or `mistral:7b`  
⚠️ Compare to `cogito:3b` or `qwen2:1.5b`  

🔍 Observe:
- Clear multi-step instructions vs vague one-liners  
- Formal tone vs casual/incomplete  
- **Token usage**: Clear ~100–130 vs Vague ~40–70
""",
    },
    {
        "title": "Friendly Greeting",
        "prompt": "Hey! 👋",
        "notes": """
✅ Use `llama3.2:3b` or `qwen3:8b`  
⚠️ Compare to `mistral:7b` or `dolphin-llama3`  

🔍 Observe:
- Friendly models reflect warmth, personality  
- Some respond with generic "Hello"  
- **Token usage**: Friendly ~40–70 vs Basic ~10–30
""",
    },
    {
        "title": "API Error (Dev)",
        "prompt": "I'm getting a 403 error when calling your payments API.",
        "notes": """
✅ Use `deepseek-coder-v2` or `qwen2.5-coder:7b-instruct`  
⚠️ Compare to `starcoder2:7b` or `cogito:3b`  

🔍 Observe:
- Specific troubleshooting: headers, keys, docs  
- Fast models miss security/auth nuance  
- **Token usage**: Smart Dev ~180–250 vs Basic ~100
""",
    },
    {
        "title": "Fraud Escalation",
        "prompt": "Someone created a bank account in my name without my permission.",
        "notes": """
✅ Use `deepseek-r1` or `qwen3:8b`  
⚠️ Compare to `llama3.2:3b` or `mistral:7b`  

🔍 Observe:
- Smart responses show seriousness, legal language  
- Fast models treat it like a generic problem  
- **Token usage**: Deep ~220–300 vs Simple ~90–130
""",
    },
]
