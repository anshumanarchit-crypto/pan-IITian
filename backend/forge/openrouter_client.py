import json
import re
from typing import Any, Dict
from openai import OpenAI

from .model_config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL


client = OpenAI(
    base_url=OPENROUTER_BASE_URL,
    api_key=OPENROUTER_API_KEY,
)


def clean_model_json(text: str) -> str:
    text = text.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return text


def extract_json(text: str) -> Dict[str, Any]:
    text = clean_model_json(text)

    try:
        return json.loads(text)
    except Exception:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())

    raise ValueError(f"Model did not return valid JSON. Raw response: {text}")


def ask_model_text(
    model: str,
    prompt: str,
    temperature: float = 0.3,
    max_tokens: int = 1600,
) -> str:
    if not OPENROUTER_API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY missing. Add it in backend/.env"
        )

    response = client.chat.completions.create(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are AyuScout Forge AI, a healthcare synthetic data engine. "
                    "You only generate fictional, privacy-safe, research-use synthetic data. "
                    "Never include real names, phone numbers, emails, addresses, hospital IDs, Aadhaar numbers, "
                    "or any real patient information. "
                    "When JSON is requested, return only valid JSON and no extra text."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.choices[0].message.content.strip()


def ask_model_json(
    model: str,
    prompt: str,
    temperature: float = 0.3,
    max_tokens: int = 1600,
) -> Dict[str, Any]:
    raw_text = ask_model_text(
        model=model,
        prompt=prompt,
        temperature=temperature,
        max_tokens=max_tokens,
    )

    return extract_json(raw_text)