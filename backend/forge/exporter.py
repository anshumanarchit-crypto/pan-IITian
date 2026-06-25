import os
import json
import csv
from datetime import datetime

EXPORT_DIR = os.path.join("data", "forge_exports")


def ensure_dirs() -> None:
    os.makedirs(os.path.join(EXPORT_DIR, "jsonl"), exist_ok=True)
    os.makedirs(os.path.join(EXPORT_DIR, "csv"), exist_ok=True)


def export_jsonl(records: list) -> str:
    ensure_dirs()

    filename = os.path.join(
        EXPORT_DIR,
        "jsonl",
        f"ayuscout_forge_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jsonl"
    )

    with open(filename, "w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    return filename


def export_csv(records: list) -> str:
    ensure_dirs()

    filename = os.path.join(
        EXPORT_DIR,
        "csv",
        f"ayuscout_forge_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    )

    rows = []

    for record in records:
        scenario = record.get("scenario", {})

        rows.append({
            "id": record.get("id"),
            "drug": scenario.get("drug"),
            "condition": scenario.get("condition"),
            "platform": scenario.get("platform"),
            "language": scenario.get("language"),
            "patient_post": record.get("patient_post"),
            "symptoms": ", ".join(record.get("symptoms", [])),
            "suspected_adverse_events": ", ".join(record.get("suspected_adverse_events", [])),
            "sentiment": record.get("sentiment"),
            "severity": record.get("severity"),
            "causality": record.get("causality"),
            "medical_score": record.get("medical_score"),
            "realism_score": record.get("realism_score"),
            "hallucination_score": record.get("hallucination_score"),
            "pii_score": record.get("pii_score"),
            "quality_score": record.get("quality_score"),
            "repaired": record.get("repaired"),
            "repair_attempts": record.get("repair_attempts"),
            "export_ready": record.get("export_ready"),
        })

    if not rows:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("")
        return filename

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    return filename