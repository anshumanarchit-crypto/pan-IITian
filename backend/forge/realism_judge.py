from .openrouter_client import ask_model_json
from .prompts import REALISM_JUDGE_PROMPT
from .model_config import REALISM_MODEL


def judge_realism(post: str) -> dict:
    prompt = REALISM_JUDGE_PROMPT.format(post=post)

    result = ask_model_json(
        model=REALISM_MODEL,
        prompt=prompt,
        temperature=0.2,
        max_tokens=1000,
    )

    result["realism_score"] = int(result.get("realism_score", 70))
    result["reason"] = result.get("reason", "")

    return result