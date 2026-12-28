# HarnessLab 🚀
### An AI Coding Agent with Harness Engineering

HarnessLab is an experimental AI coding agent built to explore **Harness Engineering** — making AI agents more reliable through controlled execution, permissions, verification, and error recovery.

Instead of simply generating code, HarnessLab uses an engineering layer to manage how an AI agent interacts with tools and executes tasks.

## ✨ Features

- **AI Code Generation:** Generates Python code using Groq LLMs.
- **Context Management:** Inspects project structure and reads project instructions.
- **Permission Control:** Manages access to tools and sensitive operations.
- **Tool Execution:** Supports file operations and Python execution.
- **Verification:** Checks execution results.
- **Error Recovery:** Implements bounded retries for failed operations.
- **Logging & Evaluation:** Tracks executions, retries, and success rates.
- **Web Dashboard:** Submit tasks and monitor agent activity.

## 🛠 Tech Stack

- Python
- Groq (GPT-OSS-20B)
- FastAPI
- HTML, CSS, JavaScript
- Pytest

## 🏗 Architecture

```text
User
  |
Web Dashboard
  |
FastAPI
  |
AI Agent + LLM
  |
Harness Layer
  |
Permissions → Tools → Execution
  |
Verification → Recovery
  |
Logging & Evaluation
```

## ⚙️ Setup

**1. Clone the repository**

```bash
git clone https://github.com/ZoonishaAbbas/HarnessLab.git
cd HarnessLab
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure `.env`**

```env
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=openai/gpt-oss-20b
```

**5. Run the backend**

```bash
uvicorn api.main:app
```

**6. Run the frontend** (in another terminal)

```bash
python -m http.server 5500 --directory frontend
```

Open `http://127.0.0.1:5500`.

## 🧪 Testing

```bash
python -m pytest -v
```

## 🎯 Project Goal

Explore how harness engineering can improve AI agent reliability through permissions, controlled tool execution, verification, and recovery.

## ⚠️ Note

HarnessLab is an experimental prototype. Its verification and execution controls are not production-grade security or sandboxing.

## 👩‍💻 Author

**Zoonisha Abbas**  
AI Engineer | Computer Engineer

[GitHub](https://github.com/ZoonishaAbbas)

---

*Engineering reliability around AI agents.*
