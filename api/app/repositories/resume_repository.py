from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.entities import Resume, Analysis


class ResumeRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, *, filename: str, file_type: str, sha256: str, extracted_text: str) -> Resume:
        resume = Resume(
            original_filename=filename[:255], file_type=file_type,
            sha256=sha256, extracted_text=extracted_text,
        )
        self.session.add(resume)
        self.session.commit()
        self.session.refresh(resume)
        return resume

    def get(self, resume_id: int) -> Resume | None:
        return self.session.get(Resume, resume_id)

    def list(self, limit: int = 100) -> list[Resume]:
        return list(self.session.scalars(select(Resume).order_by(Resume.created_at.desc()).limit(limit)))

    def delete(self, resume: Resume) -> None:
        # Delete children explicitly so SQLite development databases and PostgreSQL
        # behave consistently even when the relationship collection is not loaded.
        self.session.query(Analysis).filter(Analysis.resume_id == resume.id).delete(synchronize_session=False)
        self.session.delete(resume)
        self.session.commit()


class AnalysisRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, *, resume_id: int, coverage_score: int, matched_skills: list[dict], missing_skills: list[dict]) -> Analysis:
        analysis = Analysis(
            resume_id=resume_id, coverage_score=coverage_score,
            matched_skills=matched_skills, missing_skills=missing_skills,
        )
        self.session.add(analysis)
        self.session.commit()
        self.session.refresh(analysis)
        return analysis

    def get(self, analysis_id: int) -> Analysis | None:
        return self.session.get(Analysis, analysis_id)

    def list(self, limit: int = 100) -> list[Analysis]:
        return list(self.session.scalars(select(Analysis).order_by(Analysis.created_at.desc()).limit(limit)))
