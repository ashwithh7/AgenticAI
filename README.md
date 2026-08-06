# Gemini API Python Client & Python Venv Guide

This repository contains a production-ready Python client connecting to the Google Gemini API using the modern, unified `google-genai` SDK. It also serves as a practical guide for managing Python virtual environments and preparing projects for GitHub.

---

## 💡 What We Learned Today

### 1. Understanding Python Virtual Environments (`venv`)
* **Isolation:** A `venv` is a self-contained directory containing a Python installation for a particular version of Python, plus any additional packages.
* **Why it's needed:** We keep dependencies (like `google-genai` and `python-dotenv`) isolated inside `venv`. Deleting this folder or bypassing it by running the script with the global system interpreter results in missing packages (`ModuleNotFoundError`).
* **Avoid Global Pollution:** Running packages globally causes version conflicts between different projects. Using `venv` keeps the global setup clean.

### 2. Troubleshooting Import and Path Issues
* **The Problem:** When running a script in Python, if you see:
  `ModuleNotFoundError: No module named 'dotenv'` or `Cannot find module google.genai.errors`
  it indicates your active terminal session or IDE interpreter is referencing the global Python version rather than the local virtual environment where the packages were installed.
* **The Solution:** Always execute the script using the interpreter inside the environment:
  ```powershell
  .\venv\Scripts\python.exe main.py
  ```
  Or activate the virtual environment beforehand:
  ```powershell
  .\venv\Scripts\Activate.ps1
  python main.py
  ```

### 3. Securing Credentials for GitHub
* **Environment Variables (`.env`):** We use a `.env` file to store sensitive variables like `GEMINI_API_KEY`.
* **GitHub Push Safety:** You should never commit or push raw `.env` credentials to a public GitHub repository. To secure our keys, we:
  1. Created a `.gitignore` file to explicitly instruct Git to ignore the local `.env` and `venv/` folders.
  2. Created a `.env.example` file that contains placeholder keys to serve as a template for other developers.

---

## 🚀 Setup & Execution Instructions

### Prerequisites
* Python 3.10+ installed on your system.

### 1. Set Up the Project Environment
To activate the virtual environment and install the required dependencies:

**On Windows (PowerShell):**
```powershell
# Create venv if not already present
python -m venv venv

# Activate the virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

**On Linux / macOS:**
```bash
# Create venv if not already present
python3 -m venv venv

# Activate the virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure API Keys
1. Copy the `.env.example` template:
   ```powershell
   Copy-Item .env.example .env
   ```
2. Open the newly created `.env` file and replace `YOUR_API_KEY` with your actual Gemini API key.

---

## 🏃 Running the Application

You can prompt the Gemini API in two ways:

### Interactive Chat Mode
Run the script without arguments to open a chat loop:
```powershell
.\venv\Scripts\python.exe main.py
```
To exit the session, type `exit` or `quit`.

### Single Prompt Mode
Pass the prompt directly as a command-line argument:
```powershell
.\venv\Scripts\python.exe main.py "Explain gravity to a five-year-old"
```
