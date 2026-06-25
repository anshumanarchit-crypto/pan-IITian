import json

from .openrouter_client import ask_model_json
from .prompts import REPAIR_PROMPT
from .model_config import REPAIR_MODEL
from .safety import run_local_safety_checks


def repair_record(
    scenario: dict,
    record: dict,
    medical_issues: list,
    hallucination_issues: list,
) -> dict:
    prompt = REPAIR_PROMPT.format(
        scenario=json.dumps(scenario, indent=2),
        record=json.dumps(record, indent=2),
        medical_issues=json.dumps(medical_issues),
        hallucination_issues=json.dumps(hallucination_issues),
    )

    repaired = ask_model_json(
        model=REPAIR_MODEL,
        prompt=prompt,
        temperature=0.55,
        max_tokens=1400,
    )

    repaired["patient_post"] = repaired.get("patient_post", "")
    repaired["symptoms"] = repaired.get("symptoms", [])
    repaired["suspected_adverse_events"] = repaired.get("suspected_adverse_events", [])
    repaired["sentiment"] = repaired.get("sentiment", record.get("sentiment", "concerned"))
    repaired["severity"] = repaired.get("severity", scenario.get("severity", "Moderate"))
    repaired["causality"] = repaired.get("causality", "possible")
    repaired["local_safety_issues"] = run_local_safety_checks(repaired["patient_post"])

    return repaired