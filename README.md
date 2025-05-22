# 🤖 LLM Support Chatbot & Evaluation Suite

This project is a fully integrated **customer support chatbot & evaluation tool** powered by **local LLMs using Ollama**, designed to simulate real-world banking/tech support, compare models side-by-side, and analyze output quality through modern metrics.

Built with **Streamlit**, it provides a visual UI for:

* 💬 Chat-based support simulation
* 🧪 Model output evaluation (Unitxt)
* ⚖️ Model comparison across tone, accuracy, and token use
* 📊 Per-instance and global metrics tracking

---

## 🧰 Features

### 💬 Chat Support Tab

* Rule-based conversation flow: *intake → verify → summary → resolve*
* Session memory (for logged-in users)
* Real-time generation via Ollama
* Support state monitoring (case open/closed)
* System prompt control (for guiding tone and behavior)

### ⚖️ Compare Tab

* Compare any two local models side-by-side
* Streamed responses with token usage and timing metrics:

  * 🌀 Load Duration
  * ⏳ Total Duration
  * 📅 Prompt Tokens
  * 📤 Completion Tokens
  * ⏱️ Time to First Token (TTFT)
  * ⚡ TPOT (sec/token)
* Suggested Scenarios with:

  * 🧠 Targeted prompts
  * ✅/⚠️ Analysis of expected behaviors
  * 🧾 Token usage range expectations

### 🧪 Evaluation Tab

* Load from `support_cases.json`
* Model predictions vs expected answers
* Scored by Unitxt:

  * `ROUGE`, `SacreBLEU`, `BERTScore`
* Global & per-example metrics (CI included)
* Score table export-ready

---

## 🩺 Fine-Tuned Model Support

Support for **custom system prompts** like `meditron`:

```python
{
  "title": "Medication Compatibility – Ibuprofen & Amoxicillin",
  "model_a": "meditron:latest",
  "system_prompt_a": "You are a careful, respectful medical assistant...",
  "model_b": "llama3.2:3b"
}
```

---

## 🧠 Memory System

* User memory persisted across sessions
* Timestamped dialogue history
* Guest users run in stateless mode
* Memory clears or saves from sidebar

---

## 📊 Metrics Tracked

| Metric               | Description                     |
| -------------------- | ------------------------------- |
| 🌀 Load Duration     | Model warmup / load time        |
| ⏳ Total Duration     | Time from prompt to final token |
| 📅 Prompt Tokens     | Tokens in system + user prompt  |
| 📤 Completion Tokens | Tokens generated in response    |
| ⏱️ TTFT              | Time to First Token             |
| ⚡ TPOT               | Time per output token           |

All tracked in real time and summarized in tables.

---

## 🧪 Unitxt Evaluation Metrics

Evaluation metrics via `unitxt`:

* `metrics.rouge`
* `metrics.normalized_sacrebleu`
* `metrics.bert_score.deberta_xlarge_mnli`
* Optionally: Safety, fairness, and hallucination checks (planned)

---

## 🚀 Getting Started

### 1. Install Requirements

Make sure [Ollama](https://ollama.com) is running:

```bash
pip install -r requirements.txt
```

### 2. Pull your models

```bash
ollama pull llama3.2:3b
ollama pull qwen3:8b
# or meditron if available
```

### 3. Launch the App

```bash
streamlit run app.py
```

---

## 📁 Structure

```text
├── app.py                  # Main Streamlit entry
├── core/
│   ├── chat.py             # Prompt builder
│   ├── evaluation.py       # Unitxt scoring logic
│   ├── memory.py           # Session memory logic
│   ├── support_flow.py     # Rule-based flow engine
│   ├── user.py             # Profile & save/load
│   └── utils.py            # Metric/time helpers
├── tabs/
│   ├── eval_tab.py         # Evaluation tab
│   └── compare_tab.py      # Side-by-side model test tab
├── tests/
│   ├── support_cases.json  # Unitxt test set
│   └── compare_prompts.py  # Preset comparison prompts
├── user_data/              # Persistent memory (per user)
├── llm_conversations/      # Saved chat logs
└── requirements.txt
```

---

## 🔬 Suggested Comparison Scenarios

Built-in presets compare models like:

* ✅ `qwen3:8b` vs ⚠️ `llama3.2:3b` for tone/empathy
* ✅ `meditron` vs ⚠️ `generic` for clinical safety
* ✅ `deepseek` for technical queries
* ⚠️ Lightweight models for speed vs depth trade-offs

All with structured examples, metrics, and expected token ranges.

---

## 📜 License

MIT License. Open source. Use, modify, and improve!
