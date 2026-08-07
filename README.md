# Agentic AI Workspace 🚀

Welcome to the **Agentic AI Workspace**! This repository documents the journey of building agentic workflows and interactive systems using the Google Gemini model family. It tracks progress day-by-day from basic LLM connectivity to advanced autonomous agents.

---

## 📁 Repository Structure

```text
AgenticAI/
├── .gitignore               # Global git ignore configurations
├── README.md                # Workspace overview (This file)
├── day-1/                   # Day 1: Gemini API Interactive CLI
│   ├── .env.example         # Template for environment keys
│   ├── main.py              # CLI chat loop and single-prompt mode
│   ├── requirements.txt     # Dependencies for Day 1
│   └── README.md            # Detailed Day 1 docs
└── day-2/                   # Day 2: LangGraph Agentic CLI with Tools
    ├── .env.example         # Template for environment keys
    ├── agent.py             # Agent definition & LangGraph compiled workflow
    └── requirements.txt     # Dependencies for Day 2
```

---

## 📅 Progress Log

### [Day 1: Gemini API Interactive CLI](file:///c:/AgenticAI/day-1)
* **Goal:** Establish connection to the Gemini API using the modern, unified `google-genai` SDK and handle user prompts interactively.
* **Key Concepts:**
  * Initializing the `genai.Client`.
  * Using streaming responses (`client.models.generate_content_stream`) for a real-time typing effect.
  * Managing interactive loop terminal inputs.
* **Core Technologies:** `google-genai`, `python-dotenv`.

### [Day 2: LangGraph Agentic CLI with Tools](file:///c:/AgenticAI/day-2)
* **Goal:** Build an autonomous, tool-using agent using `LangGraph` that can search the web and execute Python code to answer complex user queries.
* **Key Concepts:**
  * Creating a stateful agent graph (`StateGraph`) with cyclic loops.
  * Binding tool calling capabilities directly to the LLM.
  * Routing execution dynamically using `tools_condition` based on whether the model decides to invoke tools.
  * Implementing a Web Search tool (`TavilySearchResults`) and a local code executor tool (`PythonREPLTool`).
* **Core Technologies:** `langgraph`, `langchain-google-genai`, `langchain-community`, `tavily-python`.

---

## ⚙️ Setup & Installation

### Prerequisites
* Python 3.10+ installed on your system.
* A Gemini API key (get one from [Google AI Studio](https://aistudio.google.com/)).
* A Tavily API key for web search capabilities (get one from [Tavily AI](https://tavily.com/)).

### 1. Clone & Navigate
```bash
git clone <your-repo-url>
cd AgenticAI
```

### 2. Configure Environment Variables
Copy the `.env.example` templates to `.env` in both folders and fill in your keys:

**For Day 1:**
```powershell
copy day-1\.env.example day-1\.env
```
Open `day-1/.env` and insert your `GEMINI_API_KEY`.

**For Day 2:**
```powershell
copy day-2\.env.example day-2\.env
```
Open `day-2/.env` and insert your `GEMINI_API_KEY` and `TAVILY_API_KEY`.

---

## 🏃 Execution Instructions

### Run Day 1: Gemini CLI
1. Navigate to the `day-1` directory, set up the virtual environment, and install dependencies:
   ```powershell
   cd day-1
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Start the interactive CLI:
   ```powershell
   python main.py
   ```
3. Or run a single query:
   ```powershell
   python main.py "Explain quantum computing in one sentence"
   ```

### Run Day 2: LangGraph Agent CLI
1. Navigate to the `day-2` directory, set up the virtual environment, and install dependencies:
   ```powershell
   cd ../day-2
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Start the Agent CLI:
   ```powershell
   python agent.py
   ```
3. Example interactive tasks you can give the agent:
   * `"What is the current stock price of Apple? Use web search."`
   * `"Write a Python script to calculate the 10th Fibonacci number and run it."`
   * `"Who won the latest Formula 1 race and what is the difference in points between 1st and 2nd place?"` (This requires a mix of searching the web and using Python to calculate the difference!).

---

## 🔒 Git Security & Best Practices

To prepare this repository for Git, we took the following standard security and cleanup actions:
1. **Separated Environment from Code:** Code files are placed at the root level of the folder (e.g. `day-2/agent.py`), keeping the virtual environment (`venv/`) purely for dependency runtime storage.
2. **Ignored Runtime Virtual Environments:** Virtual environments are huge and machine-specific. They are globally ignored via the root `.gitignore` file.
3. **Protected API Keys:** `.env` files storing secret keys are excluded globally from tracking to prevent credential leaks.
4. **Provided Configuration Templates:** `.env.example` template files are created for clean onboarding.
