"""
tools.py — Tool Use Pattern
Registered tools that agents can call at runtime.
"""

import datetime
import math


def calculate(expression: str) -> str:
    """
    Safely evaluate a math expression.
    Supports: +, -, *, /, **, sqrt, sin, cos, tan, log, pi, e
    """
    try:
        safe_dict = {
            "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos,
            "tan": math.tan,   "log": math.log, "pi":  math.pi,
            "e":   math.e,     "abs": abs,      "round": round,
        }
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        return f"{expression} = {round(result, 6)}"
    except Exception as ex:
        return f"[Calculator Error] {ex}"


def get_system_time() -> str:
    """Return the current local date and time."""
    now = datetime.datetime.now()
    return f"Current date/time: {now.strftime('%A, %B %d, %Y — %H:%M:%S')}"


def get_weather_stub(city: str = "Karachi") -> str:
    """Stub tool — returns a fixed weather response (no API needed)."""
    return f"Weather in {city}: 34°C, partly cloudy. Humidity: 72%."


# ── Tool Registry ─────────────────────────────────────────────────────────
TOOLS = {
    "calculator":  calculate,
    "system_time": get_system_time,
    "weather":     get_weather_stub,
}


def run_tool(tool_name: str, *args) -> str:
    """Dispatch a tool by name."""
    if tool_name in TOOLS:
        return TOOLS[tool_name](*args)
    return f"[ToolError] Unknown tool: '{tool_name}'"


def select_tool(goal: str) -> str:
    """
    Tool Use Pattern — keyword-based tool selector.
    Returns the best tool name for the given goal.
    """
    goal_lower = goal.lower()
    if any(k in goal_lower for k in ["calculat", "math", "+", "-", "*", "/", "=", "compute", "solve"]):
        return "calculator"
    if any(k in goal_lower for k in ["time", "date", "clock", "today", "when"]):
        return "system_time"
    if any(k in goal_lower for k in ["weather", "temperature", "forecast"]):
        return "weather"
    return "system_time"   # safe default
