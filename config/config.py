import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def validate_config():
    missing = []

    if not OPENROUTER_API_KEY:
        missing.append("OPENROUTER_API_KEY")

    if not OPENROUTER_MODEL:
        missing.append("OPENROUTER_MODEL")

    if not TAVILY_API_KEY:
        missing.append("TAVILY_API_KEY")

    if missing:
        raise ValueError(
            f"Missing environment variables: {', '.join(missing)}"
        )
