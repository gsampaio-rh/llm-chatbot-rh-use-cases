# core/evaluation.py

import json
from unitxt import create_dataset, evaluate
from unitxt.blocks import Task, InputOutputTemplate
import ollama

def load_test_cases(path="tests/support_cases.json"):
    with open(path, "r") as f:
        return json.load(f)

def build_evaluation_dataset(data):
    task = Task(
        input_fields={"question": str},
        reference_fields={"answer": str},
        prediction_type=str,
        metrics=[
            "metrics.rouge",
            "metrics.normalized_sacrebleu",
            "metrics.bert_score.deberta_xlarge_mnli",
        ],
    )

    template = InputOutputTemplate(
        instruction="You're a helpful banking support agent. Answer this complaint appropriately.",
        input_format="{question}",
        output_format="{answer}",
        postprocessors=["processors.lower_case"],
    )

    return create_dataset(
        task=task,
        template=template,
        format="formats.chat_api",
        test_set=data,
        split="test",
    )


def generate_responses(dataset, model_name="llama3.2:3b"):
    predictions = []
    for item in dataset:
        # Extract question from the source field
        question = next(
            (turn["content"] for turn in item["source"] if turn["role"] == "user"),
            "N/A",
        )
        prompt = f"You're a helpful banking support agent.\nCustomer: {question}"
        response = ollama.generate(model=model_name, prompt=prompt)
        predictions.append(response["response"].strip())
    return predictions


def run_evaluation(data, model_name="llama3.2:3b"):
    dataset = build_evaluation_dataset(data)
    preds = generate_responses(dataset, model_name=model_name)
    return evaluate(predictions=preds, dataset=dataset)
