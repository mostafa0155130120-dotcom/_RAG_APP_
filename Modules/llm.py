import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from google import genai


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

MODEL_NAME = "gemini-3.5-flash-lite"
PROMPT_PATH = PROJECT_ROOT / "Prompts" / "prompt.txt"


@lru_cache(maxsize=1)
def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured.")

    return genai.Client(api_key=api_key)


def load_prompt():
    return PROMPT_PATH.read_text(encoding="utf-8")


PROMPT_TEMPLATE = load_prompt()


def ask_gemini(question, context):
    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question
    )

    response = get_client().models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
