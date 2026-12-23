from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from sqlalchemy.orm import Session
import hashlib
from app.core.config import get_settings
from app.core.database import get_session
from app.repositories.resume_repository import ResumeRepository
from app.schemas.contracts import ResumeOut
from app.services.resume_parser import ParserFactory

ALLOWED_CONTENT_TYPES = {
    ".txt": {"text/plain", "application/octet-stream"},
    ".pdf": {"application/pdf", "application/octet-stream"},
    ".docx": {"application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/octet-stream"},
}


class ResumeController:
    """HTTP boundary for resume upload, listing, and deletion."""

    @classmethod
    def router(cls) -> APIRouter:
        router = APIRouter(prefix="/resumes", tags=["resumes"])

        @router.post("", response_model=ResumeOut, status_code=status.HTTP_201_CREATED)
        async def upload_resume(file: UploadFile = File(...), session: Session = Depends(get_session)):
            filename = (file.filename or "").replace("\\", "/").split("/")[-1].strip()
            if not filename or len(filename) > 255:
                raise HTTPException(status_code=422, detail="A valid filename (up to 255 characters) is required.")
            extension = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
            if extension not in ALLOWED_CONTENT_TYPES:
                raise HTTPException(status_code=415, detail="Unsupported file type. Upload TXT, PDF, or DOCX.")
            content_type = (file.content_type or "application/octet-stream").lower()
            if content_type not in ALLOWED_CONTENT_TYPES[extension]:
                raise HTTPException(status_code=415, detail="File extension and content type do not match.")
            max_bytes = get_settings().max_upload_bytes
            content = await file.read(max_bytes + 1)
            if len(content) > max_bytes:
                raise HTTPException(status_code=413, detail=f"File is too large. Maximum size is {max_bytes // (1024 * 1024)} MiB.")
            if not content:
                raise HTTPException(status_code=422, detail="The uploaded file is empty.")
            if extension == ".pdf" and not content.startswith(b"%PDF-"):
                raise HTTPException(status_code=422, detail="The uploaded file does not have a valid PDF signature.")
            if extension == ".docx" and not content.startswith(b"PK"):
                raise HTTPException(status_code=422, detail="The uploaded file does not look like a valid DOCX package.")
            try:
                extracted_text = ParserFactory.create(filename).parse(content)
            except ValueError as exc:
                raise HTTPException(status_code=422, detail=str(exc)) from exc
            if len(extracted_text.strip()) < 20:
                raise HTTPException(status_code=422, detail="No readable resume text was found. Use a text-based document.")
            resume = ResumeRepository(session).create(
                filename=filename, file_type=extension[1:],
                sha256=hashlib.sha256(content).hexdigest(), extracted_text=extracted_text,
            )
            return resume

        @router.get("", response_model=list[ResumeOut])
        def list_resumes(limit: int = Query(50, ge=1, le=100), session: Session = Depends(get_session)):
            return ResumeRepository(session).list(limit)

        @router.delete("/{resume_id}", status_code=status.HTTP_204_NO_CONTENT)
        def delete_resume(resume_id: int, session: Session = Depends(get_session)):
            repository = ResumeRepository(session)
            resume = repository.get(resume_id)
            if resume is None:
                raise HTTPException(status_code=404, detail="Resume not found.")
            repository.delete(resume)
            return None

        return router
