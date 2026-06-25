from .scenario_designer import create_scenario
from .patient_generator import generate_patient_record
from .validators import validate_medically
from .realism_judge import judge_realism
from .hallucination_judge import judge_hallucination
from .repair_agent import repair_record
from .scorer import calculate_quality_score, is_export_ready
from .safety import calculate_pii_score
from .model_config import MAX_REPAIR_ATTEMPTS, QUALITY_THRESHOLD


def evaluate_record(scenario: dict, record: dict) -> dict:
    medical = validate_medically(scenario, record)
    realism = judge_realism(record.get("patient_post", ""))
    hallucination = judge_hallucination(scenario, record)
    pii_score = calculate_pii_score(record.get("patient_post", ""))

    quality_score = calculate_quality_score(
        medical_score=medical.get("medical_score", 70),
        realism_score=realism.get("realism_score", 70),
        hallucination_score=hallucination.get("hallucination_score", 70),
        pii_score=pii_score,
    )

    return {
        "medical": medical,
        "realism": realism,
        "hallucination": hallucination,
        "pii_score": pii_score,
        "quality_score": quality_score,
    }


def build_output_record(
    index: int,
    scenario: dict,
    record: dict,
    evaluation: dict,
    repaired: bool,
    repair_attempts: int,
) -> dict:
    return {
        "id": f"FORGE-{index:04d}",
        "scenario": scenario,
        "patient_post": record.get("patient_post", ""),
        "symptoms": record.get("symptoms", []),
        "suspected_adverse_events": record.get("suspected_adverse_events", []),
        "sentiment": record.get("sentiment", "concerned"),
        "severity": record.get("severity", scenario.get("severity", "Moderate")),
        "causality": record.get("causality", "possible"),
        "medical_score": evaluation["medical"].get("medical_score", 70),
        "realism_score": evaluation["realism"].get("realism_score", 70),
        "hallucination_score": evaluation["hallucination"].get("hallucination_score", 70),
        "pii_score": evaluation["pii_score"],
        "quality_score": evaluation["quality_score"],
        "validation_issues": evaluation["medical"].get("issues", []),
        "hallucination_issues": evaluation["hallucination"].get("issues", []),
        "realism_reason": evaluation["realism"].get("reason", ""),
        "repaired": repaired,
        "repair_attempts": repair_attempts,
        "export_ready": is_export_ready(evaluation["quality_score"]),
    }


def run_single_pipeline(req, index: int) -> dict:
    scenario = create_scenario(req)
    record = generate_patient_record(scenario)

    evaluation = evaluate_record(scenario, record)

    repaired = False
    repair_attempts = 0

    while evaluation["quality_score"] < QUALITY_THRESHOLD and repair_attempts < MAX_REPAIR_ATTEMPTS:
        record = repair_record(
            scenario=scenario,
            record=record,
            medical_issues=evaluation["medical"].get("issues", []),
            hallucination_issues=evaluation["hallucination"].get("issues", []),
        )

        repaired = True
        repair_attempts += 1
        evaluation = evaluate_record(scenario, record)

    return build_output_record(
        index=index,
        scenario=scenario,
        record=record,
        evaluation=evaluation,
        repaired=repaired,
        repair_attempts=repair_attempts,
    )


def run_pipeline(req) -> list:
    records = []

    for index in range(1, req.records + 1):
        records.append(run_single_pipeline(req, index))

    return records