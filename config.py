import os

# ── Model Configuration ─────────────────────────────────────────────────
MODEL_NAME   = "llama3-8b-8192"   # Groq hosted model
MAX_TOKENS   = 512
TEMPERATURE  = 0.3

# ── API Key (set in environment or paste here) ──────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# ── Student Info ─────────────────────────────────────────────────────────
STUDENT_NAME = "Muhammad Hamza"
ROLL_NO      = "24108173"
COURSE       = "Agentic AI — DeepLearning.AI (Andrew Ng)"
