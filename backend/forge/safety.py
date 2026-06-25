import re
from typing import List


PII_PATTERNS = {
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "phone_10_digit": r"\b[6-9]\d{9}\b",
    "aadhaar_plain": r"\b\d{12}\b",
    "aadhaar_spaced": r"\b\d{4}\s\d{4}\s\d{4}\b",
    "credit_card_like": r"\b(?:\d[ -]*?){13,16}\b",
}


FORBIDDEN_PHRASES = [
    "synthetic data",
    "ai generated",
    "generated data",
    "mock data",
    "dataset",
    "as an ai",
    "this is fictional",
]


def detect_pii(text: str) -> List[str]:
    issues = []

    for label, pattern in PII_PATTERNS.items():
        if re.search(pattern, text, re.IGNORECASE):
            issues.append(f"PII detected: {label}")

    return issues


def detect_forbidden_phrases(text: str) -> List[str]:
    lowered = text.lower()
    issues = []

    for phrase in FORBIDDEN_PHRASES:
        if phrase in lowered:
            issues.append(f"Forbidden phrase detected: {phrase}")

    return issues


def run_local_safety_checks(text: str) -> List[str]:
    issues = []
    issues.extend(detect_pii(text))
    issues.extend(detect_forbidden_phrases(text))

    if len(text.strip()) < 80:
        issues.append("Post is too short to look realistic.")

    if len(text.strip()) > 1200:
        issues.append("Post is too long for a natural patient post.")

    return issues


def calculate_pii_score(text: str) -> int:
    return 100 if not detect_pii(text) else 0