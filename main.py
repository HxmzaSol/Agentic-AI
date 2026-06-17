"""
main.py — Entry Point
Student : Muhammad Hamza  |  Roll No. 24108173
Course  : Agentic AI — DeepLearning.AI (Andrew Ng)

Demonstrates all 4 agentic design patterns:
  - Reflection    : ReflectorAgent in agents.py
  - Tool Use      : tools.py (calculator, system_time, weather)
  - Planning      : PlannerAgent + orchestrator.py
  - Multi-Agent   : Planner → Executor → Reflector pipeline
"""

import os
from orchestrator import run_agentic_pipeline

if __name__ == "__main__":

    if not os.getenv("GROQ_API_KEY"):
        print("[INFO] GROQ_API_KEY not set — running in local tool mode (no API needed).\n")

    # ── Test A: Math Calculation (Tool Use) ───────────────────────────────
    result_a = run_agentic_pipeline("Calculate 15 * 8 + 32 / 4")
    print(f"===> Result A: {result_a}\n")

    # ── Test B: System Time (Tool Use) ────────────────────────────────────
    result_b = run_agentic_pipeline("What is the current system time?")
    print(f"===> Result B: {result_b}\n")

    # ── Test C: Weather Stub (Tool Use) ───────────────────────────────────
    result_c = run_agentic_pipeline("What is the weather in Karachi?")
    print(f"===> Result C: {result_c}\n")

    # ── Test D: Complex Math (Reflection retry demo) ──────────────────────
    result_d = run_agentic_pipeline("Compute sqrt(144) + log(100)")
    print(f"===> Result D: {result_d}\n")
