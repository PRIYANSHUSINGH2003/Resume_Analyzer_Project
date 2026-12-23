from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ResumeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    original_filename: str
    file_type: str
    sha256: str
    created_at: datetime


class AnalysisRequest(BaseModel):
    resume_id: int = Field(gt=0, description="ID returned by the resume upload endpoint")


class SkillEvidence(BaseModel):
    skill: str
    weight: int = Field(ge=0)


class AnalysisOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    resume_id: int
    coverage_score: int = Field(ge=0, le=100)
    matched_skills: list[SkillEvidence]
    missing_skills: list[SkillEvidence]
    created_at: datetime
    disclaimer: str = "Keyword coverage only; not a hiring decision or employability score."


class ErrorBody(BaseModel):
    code: str
    message: str
