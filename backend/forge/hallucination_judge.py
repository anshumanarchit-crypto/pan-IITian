import json

from .openrouter_client import ask_model_json
from .prompts import HALLUCINATION_JUDGE_PROMPT
from .model_config import HALLUCINATION_MODEL
from .safety import run_local_safety_checks


def judge_hallucination(scenario: dict, record: dict) -> dict:
    prompt = HALLUCINATION_JUDGE_PROMPT.format(
        scenario=json.dumps(scenario, indent=2),
        record=json.dumps(record, indent=2)
    )

    result = ask_model_json(
        model=HALLUCINATION_MODEL,
        prompt=prompt,
        temperature=0.15,
        max_tokens=1200,
    )

    result["hallucination_score"] = int(result.get("hallucination_score", 70))
    result["issues"] = result.get("issues", [])
    result["explanation"] = result.get("explanation", "")

    local_issues = run_local_safety_checks(record.get("patient_post", ""))

    if local_issues:
        result["issues"].extend(local_issues)
        result["hallucination_score"] = min(result["hallucination_score"], 70)

    return result