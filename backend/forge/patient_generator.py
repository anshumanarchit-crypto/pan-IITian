import json

from .openrouter_client import ask_model_json
from .prompts import PATIENT_WRITER_PROMPT
from .model_config import WRITER_MODEL
from .safety import run_local_safety_checks


def generate_patient_record(scenario: dict) -> dict:
    prompt = PATIENT_WRITER_PROMPT.format(
        scenario=json.dumps(scenario, indent=2)
    )

    record = ask_model_json(
        model=WRITER_MODEL,
        prompt=prompt,
        temperature=0.75,
        max_tokens=1400,
    )

    if "patient_post" not in record:
        record["patient_post"] = ""

    record["symptoms"] = record.get("symptoms", [])
    record["suspected_adverse_events"] = record.get("suspected_adverse_events", [])
    record["sentiment"] = record.get("sentiment", "concerned")
    record["severity"] = record.get("severity", scenario.get("severity", "Moderate"))
    record["causality"] = record.get("causality", "possible")

    local_issues = run_local_safety_checks(record["patient_post"])
    record["local_safety_issues"] = local_issues

    return record