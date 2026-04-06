# =============================================================================
# logger.py
# =============================================================================
# This file handles logging for our agent.
#
# Why log?
#   Assignment 3 explicitly requires logs of:
#     - Input (what the user asked)
#     - Selected tool (which tool the agent chose)
#     - Output (what the agent returned)
#
#   Logs help you:
#     - Debug problems ("why did the agent pick the wrong tool?")
#     - Review past conversations
#     - Understand agent behavior over time
#
# Log Format:
#   We store logs as a JSON array in logs.json.
#   Each entry is a dictionary with timestamp, input, tool_used, output.
#
#   JSON is used because:
#     - It's human-readable
#     - Easy to parse with Python
#     - Can be opened in any text editor or browser
# =============================================================================

import json       # For reading/writing JSON files
import os         # For checking if a file exists
import datetime   # For timestamping each log entry

# Path to the log file — stored in the same folder as this script
LOG_FILE = os.path.join(os.path.dirname(__file__), "logs.json")


def log_interaction(user_input: str, tool_used: str, output: str):
    """
    Saves one agent interaction to logs.json.

    Parameters:
        user_input (str) : What the user typed
        tool_used  (str) : The tool name the agent selected (or "none")
        output     (str) : The final response returned to the user
    """

    # Build a single log entry as a dictionary
    entry = {
        "timestamp" : datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "input"     : user_input,
        "tool_used" : tool_used,
        "output"    : output
    }

    # --- Load existing logs (if any) ---
    # If logs.json already exists, read it; otherwise start with an empty list
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)      # Parse the JSON array
            except json.JSONDecodeError:
                logs = []                # If file is corrupt/empty, start fresh
    else:
        logs = []

    # --- Append new entry ---
    logs.append(entry)

    # --- Write back to file ---
    # indent=2 makes the JSON pretty-printed (easier to read)
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)


def print_logs():
    """
    Prints all stored logs to the terminal in a readable format.
    Useful for reviewing past interactions during the session.
    """
    if not os.path.exists(LOG_FILE):
        print("No logs found yet.")
        return

    with open(LOG_FILE, "r") as f:
        try:
            logs = json.load(f)
        except json.JSONDecodeError:
            print("Log file is empty or corrupted.")
            return

    print("\n" + "="*60)
    print("  AGENT INTERACTION LOGS")
    print("="*60)

    for i, entry in enumerate(logs, 1):
        print(f"\n[Log #{i}] {entry['timestamp']}")
        print(f"  Input     : {entry['input']}")
        print(f"  Tool Used : {entry['tool_used']}")
        print(f"  Output    : {entry['output'][:200]}...")   # Show first 200 chars

    print("\n" + "="*60 + "\n")
