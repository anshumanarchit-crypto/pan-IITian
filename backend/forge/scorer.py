from .model_config import QUALITY_THRESHOLD


def clamp_score(value: int) -> int:
    return max(0, min(100, int(value)))


def calculate_quality_score(
    medical_score: int,
    realism_score: int,
    hallucination_score: int,
    pii_score: int,
) -> int:
    medical_score = clamp_score(medical_score)
    realism_score = clamp_score(realism_score)
    hallucination_score = clamp_score(hallucination_score)
    pii_score = clamp_score(pii_score)

    final_score = (
        medical_score * 0.30
        + realism_score * 0.30
        + hallucination_score * 0.25
        + pii_score * 0.15
    )

    return int(round(final_score))


def is_export_ready(score: int) -> bool:
    return int(score) >= QUALITY_THRESHOLD