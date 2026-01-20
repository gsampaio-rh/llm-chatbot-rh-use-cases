# 💬 Chat Tab Tutorial

## Overview

The Chat Tab is the core interactive interface for simulating customer support conversations with LLM-powered chatbots. It features rule-based conversation flows, session memory, real-time metrics, and support case management.

## Key Features

- **Interactive Chat Interface**: Real-time conversation with streaming responses
- **Support Case Flow**: Rule-based progression through intake → verify → summary → resolve
- **Session Memory**: Persistent conversation history for logged-in users
- **Real-time Metrics**: Token usage, timing, and performance metrics
- **User Profiles**: Personalized responses based on user preferences
- **Guest Mode**: Test without logging in (no memory saved)

## Getting Started

### 1. Accessing the Chat Tab

1. Launch the application: `streamlit run app.py`
2. The Chat Tab is the first tab (💬 Chat) in the main interface
3. Ensure Ollama is running and you have at least one model available

### 2. User Authentication

**Option A: Guest Mode**
- Select "(Continue as Guest)" from the sidebar
- Click "🔓 Start"
- No conversation history will be saved

**Option B: Logged-in User**
- Select an existing username from the dropdown
- Click "🔓 Start"
- Your conversation history and preferences will be loaded

### 3. Starting a Support Case

1. Click the **"🎫 Start Support Case"** button
2. The support state changes from `idle` to `intake`
3. An initial message is automatically triggered: "I need help with a support issue."

## Support Case Flow

The chatbot follows a rule-based conversation flow:

### States

1. **`idle`** - No active support case
2. **`intake`** - Gathering initial issue information
3. **`verify_identity`** - Verifying user identity
4. **`summary`** - Summarizing the case
5. **`escalate_or_resolve`** - Determining resolution path
6. **`closed`** - Case resolved

### Example Conversation Flow

```
User: "I need help with a support issue."
Bot: [Responds and asks about the issue]

User: "I was charged twice for a purchase."
Bot: [Recognizes charge/fraud/dispute keywords]
     [Moves to verify_identity state]

User: "My name is John Doe and my account number is 1234"
Bot: [Verifies and moves to summary state]

User: "Yes, that's correct"
Bot: [Moves to escalate_or_resolve, then closes case]
```

## Configuration Options

### Sidebar Settings

**Model Selection**
- Choose from available Ollama models
- Default: `llama3.2:3b`
- Models are listed from your local Ollama installation

**Enable Memory**
- Checkbox to enable/disable conversation memory
- Only works for logged-in users
- Guest mode always has memory disabled

**Fine-Tuned Behavior**
- Checkbox to enable fine-tuned model behavior
- Applies custom system prompts for specialized models

### User Profile (Logged-in Users)

View your profile in the sidebar:
- **Name**: Your display name
- **Email**: Contact email
- **Company**: Organization name
- **Tone Preference**: Preferred communication style

## Understanding Metrics

Each response displays real-time performance metrics:

### Timing Metrics
- **🌀 Load Duration**: Model warmup/load time
- **⏳ Total Duration**: Time from prompt to final token
- **⏱️ Time to First Token (TTFT)**: Latency before first response token
- **⚡ TPOT**: Time per output token (throughput)

### Token Metrics
- **📅 Prompt Tokens**: Tokens in system + user prompt
- **📤 Completion Tokens**: Tokens generated in response
- **Prompt Eval Time**: Time to process the prompt
- **Eval Duration**: Time to generate completion tokens

### Support Status
- **📟 Support Status**: Current state in the support flow
- Shows `idle`, `intake`, `verify_identity`, `summary`, `escalate_or_resolve`, or `closed`

## System Prompt Inspection

Click the **"🔍 System Prompt Injected"** expander to view:
- The complete system prompt being sent to the model
- Includes user profile, memory context, and support state
- Useful for debugging and understanding model behavior

## Memory Management

### For Logged-in Users

**Viewing History**
- Expand "📚 Conversation History" in sidebar
- View messages from your latest session
- Messages include timestamps and role indicators

**Clearing History**
- Click "🗑 Clear History" button
- Removes all conversation history
- Confirmation message appears

**Automatic Saving**
- Conversations are automatically saved when:
  - Memory is enabled
  - You're logged in
  - A message exchange completes

## Chat Management

### Saving Conversations

1. Click **"📂 Save Chat"** in the sidebar
2. Conversation is saved to `llm_conversations/` directory
3. Filename format: `YYYYMMDD_HHMMSS_username_model.json`
4. Success message confirms save location

### Clearing Chat

1. Click **"🧹 Clear Chat"** in the sidebar
2. Clears current chat history
3. Resets support state to `idle`
4. Page refreshes automatically

## Simulation Scripts

Access pre-built conversation scenarios:
1. Expand **"📋 Simulation Script Viewer"**
2. Select a scenario from the dropdown
3. View step-by-step conversation flow
4. Use as a guide for testing

## Best Practices

### For Testing
- Use Guest mode for quick tests
- Enable memory for realistic user simulation
- Monitor metrics to understand model performance
- Use simulation scripts as conversation templates

### For Production-like Testing
- Create user profiles with realistic data
- Enable memory to test persistence
- Test full support case flows
- Monitor token usage for cost estimation

### For Debugging
- Inspect system prompts to understand model input
- Check support state transitions
- Review metrics for performance issues
- Save conversations for later analysis

## Troubleshooting

**Ollama Not Running**
- Error: "🛑 Ollama not running"
- Solution: Start Ollama service before launching the app

**Model Not Available**
- Error: Model not found in dropdown
- Solution: Pull the model using `ollama pull <model_name>`

**Memory Not Saving**
- Check: Are you logged in?
- Check: Is "Enable Memory" checkbox checked?
- Guest mode never saves memory

**Support Flow Not Progressing**
- Check: Are you using keywords that trigger state changes?
- Keywords: "charge", "fraud", "dispute" for intake → verify
- Keywords: "name", "account" for verify → summary
- Keywords: "yes", "correct" for summary → escalate

## Advanced Features

### Custom System Prompts
- System prompts are automatically built from:
  - User profile and preferences
  - Conversation memory (if enabled)
  - Support state context
  - Fine-tuned behavior settings

### Streaming Responses
- Responses stream token-by-token for real-time feedback
- Cursor indicator (▌) shows generation in progress
- Metrics calculated after completion

### Support State Monitoring
- Real-time status updates below each response
- Visual indicators for case progress
- Automatic state transitions based on conversation

## Related Tutorials

- [Personalization Tab](./tutorial-personalization-tab.md) - Learn about tone detection and user profiling
- [Compare Models Tab](./tutorial-comparison-tab.md) - Compare different models' chat performance
- [Evaluation Tab](./tutorial-evaluation-tab.md) - Evaluate chat responses using metrics
