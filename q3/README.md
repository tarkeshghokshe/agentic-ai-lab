# Assignment 3: LLM-Based Agent (LangChain)

## Overview

This assignment replaces the rule-based decision logic from Assignment 1 with a
real Language Model (LLM). Instead of matching keywords manually, the LLM reads
the user's query, understands it, decides which tool to use, and returns a
meaningful response.

---

## Architecture

```
User Query
    │
    ▼
┌─────────────────────────────────────────┐
│              agent.py                   │
│                                         │
│  LLM (GPT-3.5) reads query             │
│       +                                 │
│  Tool descriptions (from tools.py)      │
│       ↓                                 │
│  ReAct Loop:                            │
│    THOUGHT → ACTION → OBSERVATION       │
│       ↓                                 │
│  Final Answer                           │
│       ↓                                 │
│  logger.py → logs.json                  │
└─────────────────────────────────────────┘
```

---

## Files

| File         | Purpose                                      |
|--------------|----------------------------------------------|
| `agent.py`   | Main entry point. Builds and runs the agent. |
| `tools.py`   | Defines 4 tools the LLM can use.             |
| `logger.py`  | Logs input, tool used, output to JSON.        |
| `logs.json`  | Auto-created log file (one entry per query). |

---

## Tools Available

| Tool                  | What it does                              |
|-----------------------|-------------------------------------------|
| `calculator`          | Evaluates math: `"12 * 8 + 5"`           |
| `get_weather`         | Returns weather for a city (mocked data) |
| `summarize_text`      | Extracts first 2 sentences as summary    |
| `get_current_datetime`| Returns today's date and time            |

---

## Setup & Installation

```bash
# 1. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate       # Mac/Linux
venv\Scripts\activate          # Windows

# 2. Install dependencies
pip install langchain langchain-openai langchain-community

# 3. Set your OpenAI API key
export OPENAI_API_KEY="your-key-here"   # Mac/Linux
set OPENAI_API_KEY=your-key-here        # Windows

# 4. Run the agent
python agent.py
```

---

## Example Interactions

```
You: What is 144 divided by 12?
Agent uses: calculator
Answer: 144 / 12 = 12.0

You: What is the weather in Mumbai?
Agent uses: get_weather
Answer: Temperature: 32°C, Humid and partly cloudy, Humidity: 78%

You: Summarize this: Machine learning is a branch of AI. It allows computers
     to learn from data. Models improve over time with more examples.
Agent uses: summarize_text
Answer: Summary: Machine learning is a branch of AI. It allows computers to learn from data.

You: What is today's date?
Agent uses: get_current_datetime
Answer: Current date: Monday, 06 April 2026 | Current time: 10:30 AM
```

---

## Key Concepts Learned

- **LLM Integration**: Using GPT-3.5 as the decision-making brain
- **ReAct Pattern**: Reason → Act → Observe → Repeat until final answer
- **Tool Abstraction**: LangChain `@tool` decorator wraps Python functions
- **AgentExecutor**: Manages the full agent loop automatically
- **Logging**: Every interaction saved to `logs.json` for review

---

## Approach

Rather than hard-coding `if "calculate" in query` rules, the LLM naturally
understands user intent. This means:
- "What's 5 squared?" → uses calculator (no keyword "calculate" needed)
- "Is it raining in Delhi?" → uses get_weather (no keyword "weather" needed)
- The agent generalizes to phrasing it has never seen before
