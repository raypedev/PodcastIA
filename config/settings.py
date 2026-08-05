from pathlib import Path

# ============================
# CONFIGURACIÓN GENERAL
# ============================

PROJECT_NAME = "PodcastAI"

BASE_DIR = Path(__file__).resolve().parent.parent

PROMPTS_DIR = BASE_DIR / "prompts"

OUTPUT_DIR = BASE_DIR / "output"

DATA_DIR = BASE_DIR / "data"

MODEL = "qwen3:8b"

OLLAMA_URL = "http://localhost:11434"