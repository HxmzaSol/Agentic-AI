"""
agents.py — Multi-Agent + Reflection Patterns

Three specialized agents:
  1. PlannerAgent   — understands the goal, decides which tool to use
  2. ExecutorAgent  — runs the selected tool
  3. ReflectorAgent — validates the output; triggers retry if needed
"""

from tools import select_tool, run_tool


# ─────────────────────────────────────────────────────────────────────────────
class PlannerAgent:
    """
    Planning Pattern (within agent level):
    Breaks the user goal into an action plan dict.
    """
    def __init__(self):
        self.name = "PlannerAgent"

    def plan(self, goal: str) -> dict:
        tool = select_tool(goal)
        # Extract argument for calculator tool
        arg = None
        if tool == "calculator":
            import re
            # Remove natural-language prefix words, keep the math expression
            cleaned = re.sub(r"^(calculate|compute|solve|evaluate|what is|find)\s*", "", goal, flags=re.IGNORECASE).strip()
            # Replace ^ with ** for Python eval
            cleaned = cleaned.replace("^", "**")
            arg = cleaned if cleaned else goal
        plan = {
            "goal":    goal,
            "tool":    tool,
            "arg":     arg,
            "steps":   ["parse_goal", "select_tool", "execute_tool", "reflect", "return_result"],
        }
        print(f"  [PlannerAgent] Plan: tool='{tool}', arg='{arg}'")
        return plan


# ─────────────────────────────────────────────────────────────────────────────
class ExecutorAgent:
    """
    Tool Use Pattern:
    Executes the tool specified in the plan.
    """
    def __init__(self):
        self.name = "ExecutorAgent"

    def execute(self, plan: dict) -> str:
        tool = plan["tool"]
        arg  = plan["arg"]
        if arg:
            result = run_tool(tool, arg)
        else:
            result = run_tool(tool)
        print(f"  [ExecutorAgent] Tool '{tool}' returned: {result}")
        return result


# ─────────────────────────────────────────────────────────────────────────────
class ReflectorAgent:
    """
    Reflection Pattern:
    Reviews the executor's output.
    Returns (is_valid: bool, feedback: str).
    """
    def __init__(self, max_retries: int = 2):
        self.name        = "ReflectorAgent"
        self.max_retries = max_retries

    def reflect(self, result: str) -> tuple:
        issues = []
        if result is None or result.strip() == "":
            issues.append("Result is empty.")
        if "Error" in result or "error" in result:
            issues.append("Result contains an error.")
        if len(result) < 3:
            issues.append("Result is suspiciously short.")

        if issues:
            feedback = "Issues found: " + " | ".join(issues)
            print(f"  [ReflectorAgent] ❌ {feedback}")
            return False, feedback
        else:
            print(f"  [ReflectorAgent] ✅ Output looks good.")
            return True, "OK"
