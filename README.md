# Smart Study Assistant (Gemini CLI Agent)

A beginner-friendly agent project built using **Gemini CLI** and **Streamlit UI**.  
This project demonstrates how to build a simple yet meaningful agent by combining:

- **Agent logic**
- **Prompt engineering**
- **External tool integration (Gemini CLI)**
- **A clean folder structure**
- **A user-friendly UI**

---

## What This Project Does

The Smart Study Assistant takes a topic (e.g., "Binary Search", "REST API", "Docker") and returns a beginner-friendly explanation that includes:

- A simple explanation of the topic
- A real-world analogy
- 2 interview tips related to the topic

---

## Project Flow (How It Works)

### 1. Streamlit UI (`app.py`)
- User enters a topic and clicks **Explain**
- UI sends the topic to the agent

### 2. Agent (`agent/study_agent.py`)
- Reads the system prompt from `prompts/system_prompt.txt`
- Combines the system prompt with user topic
- Sends the final prompt to Gemini CLI using `run_gemini()`

### 3. Gemini CLI (`utils/gemini_runner.py`)
- Uses `shutil.which("gemini")` to find the Gemini CLI executable path
- Runs Gemini CLI in a hidden subprocess using `subprocess.run()`
- Pipes the prompt to Gemini CLI
- Captures the response and returns it

### 4. Output
- Response is returned back to UI
- Streamlit displays the final answer

---

## Folder Structure

```
smart-study-agent/
│
├── app.py
├── agent/
│   ├── __init__.py
│   ├── study_agent.py
│
├── prompts/
│   └── system_prompt.txt
│
├── utils/
│   └── gemini_runner.py
│
├── requirements.txt
└── README.md
```

---

## Explanation of Each File & Folder

### `app.py` (UI Layer)
- Contains Streamlit UI logic
- Collects user input
- Calls the agent function
- Displays the result

### `agent/` (Agent Layer)
- Contains agent logic and prompt engineering
- The agent is responsible for creating the final prompt and controlling behavior

### `agent/study_agent.py`
- Reads system prompt
- Creates final prompt with user topic
- Calls Gemini CLI using `run_gemini()`

### `prompts/system_prompt.txt`
- Defines the agent's personality and behavior
- Contains instructions for Gemini to follow

### `utils/gemini_runner.py`
- Responsible for running Gemini CLI safely
- Uses `shutil` to locate the Gemini executable
- Uses `subprocess` to execute Gemini CLI and capture output

### `requirements.txt`
- Lists required Python dependencies
- Used to recreate the project environment

---

## 🛠️ Tech Stack (One-liner)

| Component | Purpose |
|----------|---------|
| **Python** | Backend logic & agent implementation |
| **Gemini CLI** | Language model execution |
| **Streamlit** | Simple UI for user interaction |
| **subprocess** | Runs Gemini CLI from Python |
| **shutil** | Locates Gemini executable on system |

---

## Tools (One-liner)

| Tool | What it does |
|------|--------------|
| **Gemini CLI** | The language model engine that generates responses |
| **Streamlit** | Builds the user interface for the agent |
| **Python subprocess** | Executes Gemini CLI as an external process |
| **Python shutil** | Finds Gemini CLI path in system PATH |

---

## 🔧 How to Run the Project

1. Create and activate a virtual environment:

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:

```bash
streamlit run app.py
```

---

## Notes -

- The agent logic is separate from UI.
- The system prompt defines agent behavior.
- Gemini CLI is an external tool, executed using subprocess.
- `shutil.which()` finds the executable path.
- The code is designed to be scalable and easy to extend.


