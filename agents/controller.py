# agents/controller.py
# [1] Orchestrates the ReAct JSON action loop with your Azure model.

import json
import os
import re
from typing import Tuple, Dict, Any, List

from openai import AzureOpenAI
from dotenv import load_dotenv

from agents.prompts import REACT_JSON_SYSTEM
from agents.tools import TOOLS

load_dotenv()

# --- Azure client (you already tested this) ---
_client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")


def _call_model(messages: List[Dict[str, str]]) -> str:
    """Call Azure chat completions and return the text content."""
    resp = _client.chat.completions.create(
        model=DEPLOYMENT,
        messages=messages,
        temperature=0.2
    )
    return resp.choices[0].message.content


def _extract_json(text: str) -> Dict[str, Any]:
    """
    Always expect a pure JSON object (no code fences).
    If the model ever wraps it, try to recover via regex.
    """
    text = (text or "").strip()
    # best case: it is pure JSON
    if text.startswith("{") and text.endswith("}"):
        return json.loads(text)

    # recover if it's embedded somewhere
    m = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not m:
        raise ValueError("No JSON object found in model output.")
    return json.loads(m.group(0))


def run_react(user_task: str, max_steps: int = 6, verbose: bool = True) -> str:
    """
    Core loop:
      - send SYSTEM + USER
      - parse {thought, action, input, final_answer}
      - dispatch tool
      - append OBSERVATION
      - stop on action == "finish"
    """
    messages: List[Dict[str, str]] = [
        {"role": "system", "content": REACT_JSON_SYSTEM},
        {"role": "user", "content": user_task},
    ]

    if verbose:
        print("\n=== ReAct JSON Controller ===")
        print(f"User task: {user_task}\n")

    for step in range(1, max_steps + 1):
        if verbose:
            print(f"\n--- Step {step} ---")

        model_out = _call_model(messages)
        if verbose:
            print("MODEL:", model_out)

        try:
            action_obj = _extract_json(model_out)
        except Exception as e:
            # If parsing fails, ask the model to reformat
            if verbose:
                print("Parse failed, requesting JSON only…")
            messages.append({
                "role": "system",
                "content": "Your previous reply was not a pure JSON object. Respond with JSON only."
            })
            continue

        thought = action_obj.get("thought", "")
        action = action_obj.get("action", "")
        action_input = action_obj.get("input", "")
        final_answer = action_obj.get("final_answer", "")

        if verbose:
            print(f"THOUGHT: {thought}")
            print(f"ACTION:  {action}")
            print(f"INPUT:   {action_input}")

        # finish?
        if action == "finish":
            if verbose:
                print("\nFINAL_ANSWER:", final_answer)
            return final_answer or "(no final_answer returned)"

        # dispatch a tool
        tool_fn = TOOLS.get(action)
        if not tool_fn:
            observation = f"ERROR: unknown action '{action}'. Valid: {list(TOOLS.keys()) + ['finish']}"
        else:
            observation = tool_fn(action_input)

        if verbose:
            print("\nOBSERVATION:")
            print(observation)

        # feed the observation back
        messages.append({"role": "assistant", "content": json.dumps(action_obj)})
        messages.append({"role": "system", "content": f"OBSERVATION: {observation}"})


    # If we exit the loop, give the model one last chance to finish
    if verbose:
        print("\n--- Max steps reached; asking model to finish ---")
    messages.append({
        "role": "system",
        "content": "You reached the step limit. Respond with {\"thought\":\"...\",\"action\":\"finish\",\"input\":\"\",\"final_answer\":\"<your concise answer>\"}."
    })
    last = _call_model(messages)
    try:
        last_obj = _extract_json(last)
        return last_obj.get("final_answer", "(no final answer)")
    except Exception:
        return last
