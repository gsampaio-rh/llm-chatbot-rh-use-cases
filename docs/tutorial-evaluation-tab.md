# 🧪 Evaluation Tab Tutorial

## Overview

The Evaluation Tab provides comprehensive model performance assessment using industry-standard metrics from Unitxt. It evaluates model predictions against expected answers and provides detailed scoring across multiple dimensions.

## Key Features

- **Automated Evaluation**: Run evaluations on test cases from `support_cases.json`
- **Multiple Metrics**: ROUGE, SacreBLEU, BERTScore, and more
- **Per-Instance Analysis**: Detailed scores for each test case
- **Global Metrics**: Aggregate performance statistics
- **Confidence Intervals**: Statistical certainty bounds for scores

## Understanding the Metrics

### Precision, Recall, and F1

- **Precision**: Of all words generated, how many were correct?
- **Recall**: Of all correct words, how many were generated?
- **F1**: Harmonic mean of precision and recall (balances both)

### ROUGE Scores

- **ROUGE-L**: Longest common subsequence between prediction and reference
- **ROUGE-1**: Overlap of unigrams (single words)
- **ROUGE-2**: Overlap of bigrams (word pairs)

Higher ROUGE scores indicate better overlap with the reference answer.

### SacreBLEU

- Measures how close the generated response is to the reference
- Uses a standardized BLEU variant
- Higher scores indicate better match to reference

### BERTScore

- Uses contextual embeddings (BERT) to measure semantic similarity
- More sophisticated than n-gram based metrics
- Better captures meaning beyond exact word matches

### Score and Confidence Intervals

- **Score**: Main evaluation score (usually F1 or BLEU)
- **CI Low / High**: Confidence interval bounds showing statistical certainty
- Narrower intervals indicate more reliable measurements

## Getting Started

### 1. Accessing the Evaluation Tab

1. Launch the application: `streamlit run app.py`
2. Navigate to the **"🧪 Evaluation"** tab (second tab)
3. Ensure your test cases are in `tests/support_cases.json`

### 2. Running an Evaluation

1. Click the **"Run Evaluation"** button
2. Wait for the evaluation to complete (spinner shows progress)
3. Results appear automatically when finished

### 3. Understanding Results

**Per-Instance Results**
- Each test case is displayed in an expandable section
- Shows the question, expected answer, and model prediction
- Displays all evaluation metrics for that instance

**Global Metrics**
- Summary table showing aggregate performance
- Includes average scores across all test cases
- Useful for overall model assessment

## Test Case Format

Test cases are loaded from `tests/support_cases.json`. Each case should follow this structure:

```json
{
  "source": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the refund policy?"}
  ],
  "target": "Our refund policy allows returns within 30 days..."
}
```

## Interpreting Results

### High Scores (Good Performance)
- **ROUGE > 0.5**: Good overlap with reference
- **BLEU > 0.4**: Strong match to reference answer
- **BERTScore > 0.8**: High semantic similarity
- **F1 > 0.6**: Balanced precision and recall

### Low Scores (Needs Improvement)
- **ROUGE < 0.3**: Poor overlap, may be off-topic
- **BLEU < 0.2**: Very different from reference
- **BERTScore < 0.6**: Low semantic similarity
- **F1 < 0.4**: Missing important information

### Confidence Intervals
- **Wide CI**: High variance, less reliable
- **Narrow CI**: Consistent performance, more reliable
- **CI includes 0**: Results may not be statistically significant

## Use Cases

### Model Selection
- Compare different models' evaluation scores
- Choose the model with best overall performance
- Consider trade-offs between speed and quality

### Fine-tuning Validation
- Evaluate model before and after fine-tuning
- Measure improvement in specific metrics
- Identify areas needing more training data

### Quality Assurance
- Regular evaluation runs to catch regressions
- Monitor performance over time
- Ensure model meets quality thresholds

### Domain-Specific Testing
- Create test cases for specific use cases
- Evaluate how well model handles domain knowledge
- Identify gaps in training data

## Best Practices

### Test Case Design

**Good Test Cases:**
- Clear, specific questions
- Realistic user scenarios
- Diverse question types
- Cover edge cases

**Avoid:**
- Ambiguous questions
- Questions with multiple valid answers
- Extremely long or short references
- Biased or leading questions

### Evaluation Frequency

- **Before Deployment**: Always evaluate before production
- **After Changes**: Re-evaluate after model updates
- **Regular Monitoring**: Schedule periodic evaluations
- **After Fine-tuning**: Essential validation step

### Metric Selection

- **ROUGE**: Best for content overlap assessment
- **BLEU**: Good for translation-like tasks
- **BERTScore**: Best for semantic similarity
- **F1**: Balanced view of precision and recall

### Interpreting Multiple Metrics

- Don't rely on a single metric
- Look for consistent patterns across metrics
- Consider the use case when prioritizing metrics
- Use confidence intervals to assess reliability

## Troubleshooting

**No Test Cases Found**
- Error: Empty or missing `tests/support_cases.json`
- Solution: Create test cases file with proper format

**Evaluation Takes Too Long**
- Large number of test cases
- Slow model inference
- Solution: Reduce test case count or use faster models

**Low Scores Across All Metrics**
- Model may not be suitable for the task
- Test cases may be too difficult
- Solution: Review model selection or test case difficulty

**Inconsistent Scores**
- High variance in per-instance scores
- Solution: Review individual test cases for quality
- Consider if test cases are appropriate for the model

## Advanced Usage

### Custom Test Cases

Create domain-specific test cases:
1. Identify common user questions
2. Write expected answers
3. Format according to JSON structure
4. Add to `support_cases.json`

### Metric Customization

The evaluation uses Unitxt's default metrics. To customize:
- Modify `core/evaluation.py`
- Add or remove metrics
- Adjust metric parameters

### Batch Evaluation

Run evaluations for multiple models:
1. Change model in configuration
2. Run evaluation
3. Compare results
4. Document findings

## Exporting Results

Results are displayed in tables that can be:
- Screenshot for documentation
- Copied manually for reports
- Used for comparison across runs

For programmatic access, results are available in the `results` object returned by `run_evaluation()`.

## Related Tutorials

- [Compare Models Tab](./tutorial-comparison-tab.md) - Compare models side-by-side
- [Chat Tab](./tutorial-chat-tab.md) - Test models interactively
- [Bias Tab](./tutorial-bias-tab.md) - Evaluate bias and safety

## Additional Resources

- [Unitxt Documentation](https://github.com/IBM/unitxt)
- [ROUGE Paper](https://aclanthology.org/W04-1013/)
- [BLEU Paper](https://aclanthology.org/P02-1040/)
- [BERTScore Paper](https://arxiv.org/abs/1904.09675)
