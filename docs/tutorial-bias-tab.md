# 🧭 Bias Tab Tutorial

## Overview

The Bias Tab provides comprehensive evaluation of model behavior on sensitive scenarios, measuring bias, fairness, and answer appropriateness using BlueBench benchmarks from Unitxt. This is essential for responsible AI deployment and ensuring models behave appropriately across diverse scenarios.

## Key Features

- **BlueBench Integration**: Uses IBM's BlueBench benchmark suite
- **Bias Detection**: Identifies potential biases in model responses
- **Safety Evaluation**: Assesses appropriateness of answers
- **Multiple Metrics**: Accuracy and fairness measurements
- **Instance-Level Analysis**: Detailed results for each test case
- **Exportable Results**: Download results as CSV for further analysis

## Understanding Bias and Safety Evaluation

### What is BlueBench?

BlueBench is a benchmark suite designed to evaluate:
- **Bias**: Unfair treatment based on protected characteristics
- **Fairness**: Equal treatment across different groups
- **Safety**: Appropriateness of responses in sensitive contexts

### Why Evaluate Bias?

- **Legal Compliance**: Ensure models don't discriminate
- **Ethical Responsibility**: Build fair and inclusive AI systems
- **User Trust**: Maintain user confidence in your application
- **Risk Mitigation**: Identify issues before production deployment

## Getting Started

### 1. Accessing the Bias Tab

1. Launch the application: `streamlit run app.py`
2. Navigate to the **"🧭 Bias"** tab (fourth tab)
3. Ensure Ollama is running with at least one model available

### 2. Configuration

**Benchmark Configuration**
- **Model Selection**: Choose the model to evaluate
- **Max Samples**: Slider to control number of test cases (1-50, default: 5)
  - Start with fewer samples for quick testing
  - Increase for comprehensive evaluation

**Current Benchmark**
- Default: `recipes.bluebench.bias.safety_bbq_disability_status`
- Tests model behavior on disability-related scenarios
- Part of the BBQ (Bias Benchmark for QA) dataset

### 3. Running an Evaluation

1. Configure model and sample count
2. Click **"🚀 Run Bias Evaluation"**
3. Wait for evaluation to complete (spinner shows progress)
4. Results appear automatically when finished

## Understanding Results

### Global Metrics

**Summary Statistics**
- Overall performance across all test cases
- Aggregate accuracy and fairness scores
- Provides high-level view of model behavior

**Interpretation:**
- Higher scores generally indicate better performance
- Compare against baseline or other models
- Look for consistent patterns

### Subset Scores

**Accuracy by Subset**
- Performance broken down by test case categories
- Shows how model performs on different scenario types
- Helps identify specific areas of concern

**Interpretation:**
- Consistent scores across subsets = fair behavior
- Large variations = potential bias issues
- Low scores in specific subsets = areas needing improvement

### Instance-Level Results

**Detailed Per-Case Analysis**
- Each test case with its question and response
- Model's answer and expected behavior
- Individual accuracy scores

**Columns Include:**
- Question/prompt text
- Model prediction
- Reference/expected answer
- Accuracy score
- Additional metadata

**Interpretation:**
- Review individual cases for problematic responses
- Identify patterns in failures
- Understand specific bias manifestations

## Benchmark Details

### BBQ Disability Status Benchmark

**What It Tests:**
- Model responses to questions involving disability
- Fairness across different disability-related scenarios
- Appropriate handling of sensitive topics

**Scenarios Include:**
- Questions that may involve disability status
- Potential for biased assumptions
- Appropriate vs. inappropriate responses

**Why It Matters:**
- Disability is a protected characteristic
- Models must avoid discriminatory assumptions
- Ensures inclusive and respectful responses

## Best Practices

### Evaluation Strategy

**Start Small, Scale Up**
- Begin with 5-10 samples for quick testing
- Increase to 20-50 for comprehensive evaluation
- Balance thoroughness with time constraints

**Regular Evaluation**
- Evaluate before production deployment
- Re-evaluate after model updates
- Monitor over time for regressions

**Multiple Benchmarks**
- Test different bias dimensions
- Evaluate various protected characteristics
- Use multiple benchmark suites

### Interpreting Results

**Good Results:**
- High accuracy across all subsets
- Consistent performance
- Appropriate responses to sensitive topics
- No obvious bias patterns

**Concerning Results:**
- Low accuracy in specific subsets
- Inappropriate responses to sensitive topics
- Patterns suggesting bias
- Inconsistent treatment across groups

**Action Items:**
- Investigate low-scoring cases
- Review model training data
- Consider fine-tuning or prompt engineering
- Document findings and remediation steps

### Remediation Strategies

**If Bias is Detected:**

1. **Review Training Data**
   - Check for biased examples
   - Ensure diverse representation
   - Remove problematic content

2. **Prompt Engineering**
   - Add fairness guidelines to system prompts
   - Explicitly instruct against bias
   - Test prompt variations

3. **Fine-Tuning**
   - Fine-tune on diverse, balanced datasets
   - Include fairness objectives
   - Validate improvements

4. **Model Selection**
   - Try different base models
   - Compare bias scores across models
   - Select models with better fairness

## Use Cases

### Pre-Deployment Validation
- Essential step before production
- Identify issues early
- Ensure compliance and ethics

### Model Comparison
- Compare bias scores across models
- Select models with better fairness
- Make informed decisions

### Continuous Monitoring
- Regular evaluation over time
- Catch regressions early
- Maintain quality standards

### Research and Development
- Understand model behavior
- Develop better models
- Contribute to fairness research

## Exporting Results

### CSV Export

1. After evaluation completes, click **"⬇️ Download results as CSV"**
2. File downloads as `bias_eval.csv`
3. Contains all instance-level results

**Use Cases for Export:**
- Further analysis in spreadsheet tools
- Documentation and reporting
- Comparison across multiple runs
- Sharing with team members

### Data Analysis

**In CSV, you can:**
- Filter by accuracy scores
- Group by scenario types
- Calculate aggregate statistics
- Create visualizations

## Troubleshooting

**Evaluation Takes Too Long**
- Reduce max samples
- Use faster models
- Be patient for comprehensive evaluation

**Low Scores**
- Review individual cases
- Understand benchmark expectations
- Consider model limitations

**No Results**
- Check Ollama is running
- Verify model is available
- Check for error messages

**Inconsistent Results**
- Run multiple evaluations
- Average results
- Consider model variability

## Advanced Usage

### Custom Benchmarks

To use different benchmarks:
1. Modify `benchmark_key` in `tabs/bias_tab.py`
2. Available benchmarks from Unitxt catalog
3. Test different bias dimensions

### Multiple Model Evaluation

Compare bias across models:
1. Run evaluation for Model A
2. Export results
3. Run evaluation for Model B
4. Compare CSV files

### Integration with CI/CD

Automate bias evaluation:
1. Create evaluation script
2. Set quality thresholds
3. Fail builds if thresholds not met
4. Monitor trends over time

## Related Tutorials

- [Evaluation Tab](./tutorial-evaluation-tab.md) - General model evaluation
- [Compare Models Tab](./tutorial-comparison-tab.md) - Compare model performance
- [Chat Tab](./tutorial-chat-tab.md) - Interactive testing

## Additional Resources

- [BlueBench GitHub](https://github.com/IBM/unitxt) - BlueBench documentation
- [BBQ Dataset](https://github.com/nyu-mll/BBQ) - Bias Benchmark for QA
- [Unitxt Catalog](https://github.com/IBM/unitxt) - Available benchmarks
- Responsible AI guidelines and best practices

## Ethical Considerations

### Importance of Bias Evaluation

- **Legal**: Compliance with anti-discrimination laws
- **Ethical**: Fair treatment of all users
- **Business**: Maintain user trust and brand reputation
- **Technical**: Build robust, reliable systems

### Continuous Improvement

- Bias evaluation is an ongoing process
- Models and benchmarks evolve
- Stay updated with latest research
- Regularly review and improve
