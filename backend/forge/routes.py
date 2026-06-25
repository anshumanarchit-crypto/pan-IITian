from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from .schemas import GenerateRequest
from .agent_orchestrator import run_pipeline
from .exporter import export_jsonl, export_csv

router = APIRouter()

GENERATED_RECORDS = []


@router.post("/generate")
def generate_records(req: GenerateRequest):
    try:
        records = run_pipeline(req)

        GENERATED_RECORDS.clear()
        GENERATED_RECORDS.extend(records)

        return {
            "message": "AyuScout Forge AI generated synthetic patient records successfully",
            "count": len(records),
            "records": records,
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/records")
def get_records():
    return {
        "count": len(GENERATED_RECORDS),
        "records": GENERATED_RECORDS,
    }


@router.get("/export/jsonl")
def download_jsonl():
    if not GENERATED_RECORDS:
        raise HTTPException(status_code=404, detail="No records generated yet")

    ready_records = [
        record for record in GENERATED_RECORDS
        if record.get("export_ready")
    ]

    if not ready_records:
        raise HTTPException(
            status_code=400,
            detail="No export-ready records found. Generate again or lower threshold."
        )

    path = export_jsonl(ready_records)

    return FileResponse(
        path,
        media_type="application/json",
        filename="ayuscout_forge_export.jsonl",
    )


@router.get("/export/csv")
def download_csv():
    if not GENERATED_RECORDS:
        raise HTTPException(status_code=404, detail="No records generated yet")

    ready_records = [
        record for record in GENERATED_RECORDS
        if record.get("export_ready")
    ]

    if not ready_records:
        raise HTTPException(
            status_code=400,
            detail="No export-ready records found. Generate again or lower threshold."
        )

    path = export_csv(ready_records)

    return FileResponse(
        path,
        media_type="text/csv",
        filename="ayuscout_forge_export.csv",
    )