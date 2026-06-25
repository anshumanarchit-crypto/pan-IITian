from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


class GenerateRequest(BaseModel):
    drug: str = Field(..., example="Metformin")
    condition: str = Field(..., example="Type 2 Diabetes")
    language: str = Field(default="English", example="English")
    platform: str = Field(default="Reddit", example="Reddit")
    severity: str = Field(default="Moderate", example="Moderate")
    records: int = Field(default=1, ge=1, le=10, example=1)


class PatientScenario(BaseModel):
    age_group: str
    gender_context: str
    drug: str
    condition: str
    duration: str
    platform: str
    language: str
    severity: str
    emotion: str
    treatment_context: str
    symptom_timeline: str
    writing_style: str
    uncertainty_reason: str


class GeneratedPatientPost(BaseModel):
    patient_post: str
    symptoms: List[str]
    suspected_adverse_events: List[str]
    sentiment: str
    severity: str
    causality: str


class MedicalValidationResult(BaseModel):
    medical_score: int
    valid: bool
    issues: List[str]
    explanation: str


class RealismResult(BaseModel):
    realism_score: int
    reason: str


class HallucinationResult(BaseModel):
    hallucination_score: int
    issues: List[str]
    explanation: str


class ForgeRecord(BaseModel):
    id: str
    scenario: Dict[str, Any]
    patient_post: str
    symptoms: List[str]
    suspected_adverse_events: List[str]
    sentiment: str
    severity: str
    causality: str

    medical_score: int
    realism_score: int
    hallucination_score: int
    pii_score: int
    quality_score: int

    validation_issues: List[str]
    hallucination_issues: List[str]
    realism_reason: str

    repaired: bool
    repair_attempts: int
    export_ready: bool


class GenerateResponse(BaseModel):
    message: str
    count: int
    records: List[ForgeRecord]