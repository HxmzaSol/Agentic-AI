"""
orchestrator.py — Planning Pattern (top-level)

The Orchestrator coordinates all agents in a multi-step pipeline:
  Step 1: PlannerAgent  — parse goal & build action plan
  Step 2: ExecutorAgent — run the selected tool
  Step 3: ReflectorAgent — validate output; retry if needed
  Step 4: Return final result
"""

from agents import PlannerAgent, ExecutorAgent, ReflectorAgent


def run_agentic_pipeline(goal: str) -> str:
    print(f"\n{'='*55}")
    print(f"  GOAL: {goal}")
    print(f"{'='*55}")

    planner   = PlannerAgent()
    executor  = ExecutorAgent()
    reflector = ReflectorAgent(max_retries=2)

    # ── Step 1: Plan ──────────────────────────────────────────────────────
    print("\n[Step 1] Planning...")
    plan = planner.plan(goal)

    # ── Step 2 + 3: Execute → Reflect (with retry loop) ──────────────────
    result   = None
    attempts = 0

    while attempts <= reflector.max_retries:
        attempts += 1
        print(f"\n[Step 2] Executing (attempt {attempts})...")
        result = executor.execute(plan)

        print(f"\n[Step 3] Reflecting...")
        is_valid, feedback = reflector.reflect(result)

        if is_valid:
            break
        else:
            print(f"  Retrying due to: {feedback}")
            if attempts > reflector.max_retries:
                result = f"[Pipeline] Max retries reached. Last output: {result}"
                break

    # ── Step 4: Return ────────────────────────────────────────────────────
    print(f"\n[Step 4] Final result ready.\n")
    return result
