from .schemas import GenerateRequest
from .openrouter_client import ask_model_json
from .prompts import SCENARIO_PROMPT
from .model_config import SCENARIO_MODEL


def create_scenario(req: GenerateRequest) -> dict:
    prompt = SCENARIO_PROMPT.format(
        drug=req.drug,
        condition=req.condition,
        language=req.language,
        platform=req.platform,
        severity=req.severity,
    )

    scenario = ask_model_json(
        model=SCENARIO_MODEL,
        prompt=prompt,
        temperature=0.45,
        max_tokens=1200,
    )

    required_keys = [
        "age_group",
        "gender_context",
        "drug",
        "condition",
        "duration",
        "platform",
        "language",
        "severity",
        "emotion",
        "treatment_context",
        "symptom_timeline",
        "writing_style",
        "uncertainty_reason",
    ]

    for key in required_keys:
        if key not in scenario:
            scenario[key] = "not specified"

    scenario["drug"] = req.drug
    scenario["condition"] = req.condition
    scenario["platform"] = req.platform
    scenario["language"] = req.language
    scenario["severity"] = req.severity

    return scenario