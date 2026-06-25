import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_BASE_URL = os.getenv(
    "OPENROUTER_BASE_URL",
    "https://openrouter.ai/api/v1"
)

SCENARIO_MODEL = os.getenv(
    "SCENARIO_MODEL",
    "qwen/qwen3-235b-a22b:free"
)

WRITER_MODEL = os.getenv(
    "WRITER_MODEL",
    "deepseek/deepseek-chat-v3-0324:free"
)

VALIDATOR_MODEL = os.getenv(
    "VALIDATOR_MODEL",
    "deepseek/deepseek-r1:free"
)

REALISM_MODEL = os.getenv(
    "REALISM_MODEL",
    "qwen/qwen3-235b-a22b:free"
)

HALLUCINATION_MODEL = os.getenv(
    "HALLUCINATION_MODEL",
    "deepseek/deepseek-r1:free"
)

REPAIR_MODEL = os.getenv(
    "REPAIR_MODEL",
    "qwen/qwen3-235b-a22b:free"
)

QUALITY_THRESHOLD = int(os.getenv("FORGE_QUALITY_THRESHOLD", "85"))
MAX_REPAIR_ATTEMPTS = int(os.getenv("FORGE_MAX_REPAIR_ATTEMPTS", "1"))