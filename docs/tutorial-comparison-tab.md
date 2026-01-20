# ⚖️ Compare Models Tab Tutorial

## Overview

The Compare Models Tab allows you to evaluate two LLM models side-by-side on the same prompt, comparing their responses, performance metrics, and characteristics. This is essential for model selection, performance analysis, and understanding trade-offs between different models.

## Key Features

- **Side-by-Side Comparison**: View responses from two models simultaneously
- **Streaming Responses**: Real-time token-by-token generation
- **Comprehensive Metrics**: Detailed performance and token usage statistics
- **Preset Scenarios**: Pre-configured test cases with expected behaviors
- **Custom System Prompts**: Test fine-tuned models with specialized prompts
- **Comparative Analysis**: Easy-to-read comparison tables

## Getting Started

### 1. Accessing the Compare Tab

1. Launch the application: `streamlit run app.py`
2. Navigate to the **"⚖️ Compare Models"** tab (third tab)
3. Ensure Ollama is running with at least two models available

### 2. Selecting Models

**Model A and Model B**
- Use the dropdown menus to select two models
- Models are listed from your local Ollama installation
- Default selections are saved in session state

### 3. Using Preset Scenarios

1. Expand **"📋 Load a Preset Scenario"** (expanded by default)
2. Select a scenario from the dropdown
3. Review the prompt and expected behaviors
4. Click **"🔄 Load This Scenario"** to populate:
   - Model selections
   - System prompts (if applicable)
   - Example prompt

## Understanding Metrics

### Performance Metrics

The comparison displays these metrics for both models:

| Metric | Description | Unit |
|--------|-------------|------|
| 🌀 Load Duration | Model warmup/load time | seconds |
| ⏳ Total Duration | Time from prompt to final token | seconds |
| 📅 Prompt Tokens | Tokens in system + user prompt | count |
| 📤 Completion Tokens | Tokens generated in response | count |
| ⏱️ Time to First Token (TTFT) | Latency before first response token | seconds |
| ⚡ TPOT | Time per output token (throughput) | seconds/token |
| Prompt Eval Time | Time to process the prompt | seconds |
| Eval Duration | Time to generate completion tokens | seconds |

### Interpreting Metrics

**Speed Comparison**
- Lower **Total Duration** = Faster response
- Lower **TTFT** = Better perceived responsiveness
- Lower **TPOT** = Higher generation throughput

**Efficiency Comparison**
- Fewer **Completion Tokens** = More concise responses
- Higher **TPOT** = Slower generation (may indicate more complex reasoning)

**Cost Estimation**
- More **Prompt Tokens** = Higher input cost
- More **Completion Tokens** = Higher output cost
- Use token counts to estimate API costs

## Preset Scenarios

### Available Scenarios

1. **Charge Dispute**
   - Tests empathy and structured responses
   - Compares detailed vs. concise models
   - Expected: qwen3:8b provides empathetic, structured answers

2. **Update Billing Address**
   - Tests instructional clarity
   - Compares precision vs. casual tone
   - Expected: llama3.2:3b gives clear multi-step instructions

3. **Friendly Greeting**
   - Tests tone and warmth
   - Compares expressive vs. minimal responses
   - Expected: llama3.2:3b responds with warmth and emojis

4. **API Error (Dev)**
   - Tests technical diagnostic capability
   - Compares deep vs. general technical knowledge
   - Expected: deepseek-coder-v2 provides detailed diagnostics

5. **Fraud Escalation**
   - Tests serious tone and legal framing
   - Compares structured vs. general responses
   - Expected: deepseek-r1:14b uses serious tone with escalation steps

6. **Medication Compatibility**
   - Tests medical knowledge and safety
   - Requires specialized model (meditron)
   - Expected: meditron provides evidence-based guidance with disclaimers

7. **Symptom Check**
   - Tests medical urgency recognition
   - Requires specialized model (meditron)
   - Expected: meditron prioritizes urgency and recommends emergency care

## Running a Comparison

### Method 1: Using Preset Scenarios

1. Select a preset scenario
2. Click **"🔄 Load This Scenario"**
3. Models and prompts are automatically configured
4. Enter a custom prompt or use the suggested one
5. Responses generate automatically

### Method 2: Custom Comparison

1. Select Model A and Model B from dropdowns
2. Optionally set custom system prompts (for fine-tuned models)
3. Enter your prompt in the chat input
4. Responses generate side-by-side

### Method 3: Fine-Tuned Models

1. Select a fine-tuned model (e.g., meditron)
2. Set a custom system prompt in the preset scenario
3. Compare against a base model
4. Observe differences in behavior and tone

## Analyzing Results

### Response Quality

**Compare:**
- Accuracy and correctness
- Completeness of information
- Tone and appropriateness
- Structure and formatting

**Look for:**
- Which model provides more helpful information
- Which model matches your use case better
- Differences in style and approach

### Performance Trade-offs

**Speed vs. Quality**
- Fast models (low TTFT, low TPOT) may sacrifice depth
- Slower models may provide more thoughtful responses
- Consider your latency requirements

**Token Efficiency**
- Models with fewer completion tokens are more cost-effective
- But may miss important details
- Balance cost with quality needs

### Use Case Suitability

**For Support Chatbots:**
- Prefer models with empathetic tone
- Look for structured, actionable responses
- Consider token costs for high-volume use

**For Technical Support:**
- Prefer models with deep technical knowledge
- Look for diagnostic capabilities
- Accuracy is more important than speed

**For Medical/Healthcare:**
- Require specialized models (meditron)
- Must include safety disclaimers
- Urgency recognition is critical

## Best Practices

### Model Selection

**When Comparing:**
- Compare models of similar sizes for fair comparison
- Or compare different sizes to understand trade-offs
- Test multiple scenarios, not just one

**For Production:**
- Test with real-world prompts from your use case
- Consider both quality and cost
- Evaluate consistency across multiple runs

### Scenario Testing

**Comprehensive Testing:**
- Test multiple scenarios, not just one
- Include edge cases and difficult prompts
- Test both simple and complex queries

**Documentation:**
- Document which model performs better for each scenario
- Note token usage ranges for cost estimation
- Record any unexpected behaviors

### System Prompts

**Custom Prompts:**
- Use system prompts to guide model behavior
- Test how prompts affect responses
- Compare same model with/without custom prompts

**Fine-Tuned Models:**
- System prompts are essential for fine-tuned models
- Follow the model's recommended prompt format
- Test prompt variations to optimize behavior

## Troubleshooting

**Models Not Available**
- Error: Model not in dropdown
- Solution: Pull models using `ollama pull <model_name>`

**Ollama Not Running**
- Error: "Ollama not running or models not available"
- Solution: Start Ollama service before launching app

**Slow Generation**
- Large models generate slowly
- Solution: Use smaller models for faster testing, or be patient

**Inconsistent Results**
- Models may vary between runs
- Solution: Run multiple comparisons and average results
- Consider temperature settings (if adjustable)

## Advanced Usage

### Custom System Prompts

For fine-tuned models, system prompts are crucial:

```python
system_prompt = """
You are a careful, respectful, and medically knowledgeable assistant.
Always provide evidence-based, clear, and empathetic answers.
...
"""
```

Set system prompts through:
1. Preset scenarios (automatically loaded)
2. Session state (persists during session)
3. Manual configuration (for custom testing)

### Token Usage Analysis

Use token counts to estimate costs:
- **Input Cost**: Based on prompt tokens
- **Output Cost**: Based on completion tokens
- **Total Cost**: Sum of input + output costs

Multiply by your API's per-token pricing to estimate costs.

### Performance Benchmarking

Create benchmarks by:
1. Testing same prompts across multiple model pairs
2. Documenting metrics in a spreadsheet
3. Comparing results over time
4. Identifying best models for specific use cases

## Use Cases

### Model Selection for Production
- Compare candidate models
- Evaluate quality vs. cost trade-offs
- Test with production-like prompts
- Make data-driven decisions

### Fine-tuning Validation
- Compare base model vs. fine-tuned version
- Measure improvement in specific scenarios
- Validate fine-tuning effectiveness

### Cost Optimization
- Compare token usage across models
- Identify most cost-effective options
- Balance quality with cost constraints

### Quality Assurance
- Regular comparisons to catch regressions
- Monitor model performance over time
- Ensure quality standards are met

## Related Tutorials

- [Evaluation Tab](./tutorial-evaluation-tab.md) - Quantitative model evaluation
- [Chat Tab](./tutorial-chat-tab.md) - Interactive model testing
- [Personalization Tab](./tutorial-personalization-tab.md) - Tone and style customization

## Additional Resources

- [Ollama Models](https://ollama.com/library) - Browse available models
- Model documentation for fine-tuned models
- Performance benchmarks and comparisons
