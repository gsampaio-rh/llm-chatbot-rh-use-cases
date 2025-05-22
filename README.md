# 🤖 LLM Support Chatbot & Evaluation Suite

This project is a fully integrated **customer support chatbot** powered by **local LLMs via Ollama**, with support for:

- 💬 **Interactive banking support conversations**
- 🧠 **User memory tracking by session**
- 🧪 **Automatic response evaluation using Unitxt**
- 📊 **Global and per-instance metrics**
- 🔧 **User management and session logging**

Built with **Streamlit**, it provides a clean interface to simulate customer scenarios, run evaluations, and inspect LLM quality.

---

## 🧰 Features

### 💬 Chatbot Interface

- Rule-based phase progression for simulated support (e.g., _intake → verify → resolve_).
- Memory of previous sessions (if user is logged in).
- Real-time LLM generation using **Ollama**.

### 🧪 Evaluation Tab

- Load test cases and run them through LLMs.
- Evaluate predictions with `unitxt` using:
  - ROUGE
  - SacreBLEU
  - BERTScore
- Visual metrics summary with confidence intervals.

### 🧠 Persistent User Data

- User login & profile system.
- Memory saved across sessions with timestamps.
- Uploaded document support (extendable).

---

## 🚀 Getting Started

### 1. Install Requirements

Make sure [Ollama](https://ollama.com) is installed and running.

```bash
pip install -r requirements.txt
````

### 2. Download a Model

Example:

```bash
ollama run llama3.2:3b
```

### 3. Launch the App

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```text
├── app.py                 # Main Streamlit app
├── tabs/
│   └── eval_tab.py        # Evaluation tab interface
├── core/
│   ├── chat.py            # Prompt building
│   ├── evaluation.py      # Test suite logic
│   ├── memory.py          # Session tracking
│   ├── support_flow.py    # Rule-based flow engine
│   ├── user.py            # User management
│   └── utils.py           # Metric helpers
├── user_data/             # Saved user profiles & sessions
├── tests/
│   └── support_cases.json # Evaluation test cases
├── llm_conversations/     # Exported conversation logs
└── requirements.txt
```

---

## 📊 Evaluation Example

Run the test suite on predefined support cases via the **Evaluation** tab. It shows:

* The user's original query
* The expected vs model-generated answer
* Instance-level metrics
* Aggregated global metrics with confidence intervals

Metrics like ROUGE, SacreBLEU, and BERTScore are automatically computed using `unitxt`.

---

## 🧑‍💻 Adding More Test Cases

Edit or extend the file:

```json
tests/support_cases.json
```

Format:

```json
[
  {
    "question": "I was charged twice at the grocery store.",
    "answer": "Sorry to hear that. Please confirm your name and account number so we can help resolve this."
  },
  ...
]
```

---

## 📌 Notes

* Guest users do not persist memory.
* Model options are fetched dynamically from `ollama list`.
* Each session is timestamped and exportable.

---

## 🛠️ Future Ideas

* Plug-in document upload for RAG scenarios
* LLM-as-a-judge metrics integration
* Visualization dashboard for metric trends
* Fine-tuning feedback loop

---

## 👥 Authors & Contributions

Created by Gabriel Sampaio.

Open to contributions. Please file an issue or PR!

---

## 📜 License

MIT License – use, modify, distribute freely.
