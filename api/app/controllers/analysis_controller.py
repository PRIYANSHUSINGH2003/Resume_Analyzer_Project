from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app.core.database import get_session
from app.repositories.resume_repository import ResumeRepository, AnalysisRepository
from app.schemas.contracts import AnalysisRequest, AnalysisOut
from app.services.analyzer import AnalysisService
from app.services.events import event_bus


class AnalysisController:
    """HTTP boundary for analysis creation and result retrieval."""

    @classmethod
    def router(cls) -> APIRouter:
        router = APIRouter(prefix="/analyses", tags=["analyses"])

        @router.post("", response_model=AnalysisOut, status_code=status.HTTP_201_CREATED)
        def create_analysis(payload: AnalysisRequest, session: Session = Depends(get_session)):
            resume = ResumeRepository(session).get(payload.resume_id)
            if resume is None:
                raise HTTPException(status_code=404, detail="Resume not found. Upload a resume before analyzing it.")
            result = AnalysisService().analyze(resume.extracted_text)
            analysis = AnalysisRepository(session).create(resume_id=resume.id, **result)
            event_bus.publish("analysis.completed", {
                "analysis_id": analysis.id, "resume_id": resume.id,
                "coverage_score": analysis.coverage_score,
            })
            return analysis

        @router.get("", response_model=list[AnalysisOut])
        def list_analyses(limit: int = Query(50, ge=1, le=100), session: Session = Depends(get_session)):
            return AnalysisRepository(session).list(limit)

        @router.get("/{analysis_id}", response_model=AnalysisOut)
        def get_analysis(analysis_id: int, session: Session = Depends(get_session)):
            analysis = AnalysisRepository(session).get(analysis_id)
            if analysis is None:
                raise HTTPException(status_code=404, detail="Analysis not found.")
            return analysis

        return router
