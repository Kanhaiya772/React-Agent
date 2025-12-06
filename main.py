# main.py
# [1] Simple CLI: python main.py "your question"
import sys
from agents.controller import run_react

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"<your task/question>\"")
        return
    task = sys.argv[1]
    final = run_react(task, max_steps=10, verbose=True)
    print("\n====================")
    print("FINAL ANSWER:\n", final)

if __name__ == "__main__":
    main()
