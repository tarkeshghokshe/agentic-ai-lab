# =============================================================================
# agent.py
# =============================================================================
# Assignment 3: LLM-Based Agent using LangChain + Ollama (100% Free & Local)
#
# How it works:
#   User types a query
#       ↓
#   Ollama (Llama 3 running locally) reads the query + tool descriptions
#       ↓
#   LLM decides which tool to call (e.g. calculator, get_weather)
#       ↓
#   LangChain runs the actual Python function
#       ↓
#   Result goes back to LLM → formats a final human-friendly answer
#       ↓
#   We log and display the answer
#
# No API key needed. No internet needed after setup. Runs on your laptop.
# =============================================================================

import os
from langchain import hub
from langchain.agents import create_react_agent, AgentExecutor
from langchain_ollama import ChatOllama          # Local Ollama — no API key!

from tools import all_tools
from logger import log_interaction, print_logs


# =============================================================================
# STEP 1: Configure the LLM (Ollama / Llama 3)
# =============================================================================
# ChatOllama connects to the Ollama server running on your machine.
# Ollama listens at http://localhost:11434 by default.
#
# model="llama3"  → the model you downloaded with: ollama pull llama3
# temperature=0   → deterministic output (best for agents — no randomness)
#
# If you downloaded llama3.2:1b instead, change model to "llama3.2:1b"
# =============================================================================

def create_llm():
    """
    Creates and returns the Ollama LLM instance.
    No API key needed — runs 100% locally on your machine.
    Make sure `ollama serve` is running in a separate terminal!
    """
    print("[*] Connecting to Ollama (Llama 3) running locally...")
    llm = ChatOllama(
        model="llama3",   # Change to "llama3.2:1b" if you pulled the small model
        temperature=0,    # 0 = consistent answers (best for agents)
    )
    print("[*] Connected!\n")
    return llm


# =============================================================================
# STEP 2: Load the ReAct Prompt
# =============================================================================
# ReAct = Reason + Act — the agent follows this loop:
#
#   THOUGHT  : "User wants weather. I should use get_weather."
#   ACTION   : get_weather("Mumbai")
#   OBSERVE  : "Temperature: 32°C, Humid..."
#   THOUGHT  : "I have the answer now."
#   FINAL ANSWER: "The weather in Mumbai is 32°C and humid."
#
# We pull a standard ReAct prompt from LangChain Hub.
# It tells the LLM how to format its thoughts and when to stop.
# =============================================================================

def load_prompt():
    """
    Pulls the standard ReAct prompt template from LangChain Hub.
    Needs internet on first run — cached locally after that.
    """
    print("[*] Loading ReAct prompt from LangChain Hub...")
    prompt = hub.pull("hwchase17/react")
    print("[*] Prompt loaded!\n")
    return prompt


# =============================================================================
# STEP 3: Extract tool name from agent's intermediate steps
# =============================================================================
# After the agent runs, LangChain gives us "intermediate_steps":
#   a list of (AgentAction, tool_output) tuples
# AgentAction.tool = the name of the tool that was called
# We extract this for our logs.
# =============================================================================

def extract_tool_name(intermediate_steps) -> str:
    if not intermediate_steps:
        return "none (LLM answered directly)"
    tools_used = [step[0].tool for step in intermediate_steps]
    return ", ".join(tools_used)


# =============================================================================
# STEP 4: Build the Agent
# =============================================================================
# create_react_agent(llm, tools, prompt):
#   Combines LLM + tools + ReAct prompt into a runnable chain
#
# AgentExecutor wraps the agent and manages the think→act→observe loop:
#   verbose=True          → prints each reasoning step (great for learning!)
#   handle_parsing_errors → prevents crashes on weird LLM output
#   max_iterations=5      → safety limit to stop infinite loops
# =============================================================================

def build_agent(llm, prompt):
    """
    Creates the ReAct agent and wraps it in an AgentExecutor.
    """
    print("[*] Building agent...")
    agent_chain = create_react_agent(llm, all_tools, prompt)

    executor = AgentExecutor(
        agent=agent_chain,
        tools=all_tools,
        verbose=True,               # Show reasoning steps in terminal
        handle_parsing_errors=True, # Handle any LLM formatting errors
        max_iterations=5            # Stop after 5 think/act cycles max
    )
    print("[*] Agent ready!\n")
    return executor


# =============================================================================
# STEP 5: Process a single user query
# =============================================================================

def process_query(executor, user_input: str) -> str:
    """
    Sends the user query to the agent and returns the final answer.
    Logs: input, tool used, output → logs.json
    """
    print(f"\n{'='*60}")
    print(f"  YOU: {user_input}")
    print(f"{'='*60}\n")

    try:
        # invoke() runs the full ReAct loop and returns:
        # {
        #   "output": "Final answer string",
        #   "intermediate_steps": [(AgentAction, tool_output), ...]
        # }
        result = executor.invoke({"input": user_input})

        final_answer = result.get("output", "No answer produced.")
        intermediate_steps = result.get("intermediate_steps", [])
        tool_used = extract_tool_name(intermediate_steps)

        # Save to logs.json
        log_interaction(user_input, tool_used, final_answer)

        print(f"\n{'='*60}")
        print(f"  ANSWER    : {final_answer}")
        print(f"  TOOL USED : {tool_used}")
        print(f"{'='*60}\n")

        return final_answer

    except Exception as e:
        error_msg = f"Agent error: {str(e)}"
        log_interaction(user_input, "error", error_msg)
        print(f"\n[ERROR] {error_msg}\n")
        return error_msg


# =============================================================================
# STEP 6: Main interactive loop
# =============================================================================

def main():
    print("\n" + "="*60)
    print("  ASSIGNMENT 3: LLM-Based Agent")
    print("  Powered by: LangChain + Ollama (Llama 3) — 100% Free!")
    print("="*60)
    print("\n  Available tools:")
    print("    • calculator           — e.g. 'what is 12 * 8?'")
    print("    • get_weather          — e.g. 'weather in Mumbai'")
    print("    • summarize_text       — e.g. 'summarize: <long text>'")
    print("    • get_current_datetime — e.g. 'what is today's date?'")
    print("\n  Special commands:")
    print("    • logs  → view all past interactions")
    print("    • quit  → exit")
    print("="*60 + "\n")

    # Build the agent once, reuse for every query
    llm = create_llm()
    prompt = load_prompt()
    executor = build_agent(llm, prompt)

    print("[Agent is ready! Start asking questions.]\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exit"):
                print("\nGoodbye! Check logs.json for your session history.\n")
                break
            elif user_input.lower() == "logs":
                print_logs()
                continue

            process_query(executor, user_input)

        except KeyboardInterrupt:
            print("\n\n[Interrupted] Exiting. Goodbye!\n")
            break


if __name__ == "__main__":
    main()