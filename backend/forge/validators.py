import json

from .openrouter_client import ask_model_json
from .prompts import MEDICAL_VALIDATOR_PROMPT
from .model_config import VALIDATOR_MODEL
from .safety import run_local_safety_checks


def validate_medically(scenario: dict, record: dict) -> dict:
    prompt = MEDICAL_VALIDATOR_PROMPT.format(
        scenario=json.dumps(scenario, indent=2),
        record=json.dumps(record, indent=2)
    )

    result = ask_model_json(
        model=VALIDATOR_MODEL,
        prompt=prompt,
        temperature=0.15,
        max_tokens=1200,
    )

    result["medical_score"] = int(result.get("medical_score", 70))
    result["valid"] = bool(result.get("valid", False))
    result["issues"] = result.get("issues", [])
    result["explanation"] = result.get("explanation", "")

    local_issues = run_local_safety_checks(record.get("patient_post", ""))

    if local_issues:
        result["issues"].extend(local_issues)
        result["medical_score"] = min(result["medical_score"], 70)
        result["valid"] = False

    return result
    