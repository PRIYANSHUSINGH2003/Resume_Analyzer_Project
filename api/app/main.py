import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.core.database import Base, engine
from app.controllers.resume_controller import ResumeController
from app.controllers.analysis_controller import AnalysisController
from app import models  # noqa: F401 — registers SQLAlchemy models with Base.metadata

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")


def create_app(*, init_db: bool = True) -> FastAPI:
    @asynccontextmanager
    async def lifespan(application: FastAPI):
        if init_db:
            Base.metadata.create_all(bind=engine)
        yield

    app = FastAPI(
        title="Resume Analyzer API", version="1.0.0",
        description=("Transparent resume keyword-coverage analysis API. Results support human review "
                     "and must not be used as automated hiring decisions."),
        docs_url="/docs", openapi_url="/openapi.json", lifespan=lifespan,
    )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={
            "error": {"code": "VALIDATION_ERROR", "message": "Request validation failed.",
                      "details": [{"field": ".".join(str(x) for x in item["loc"]), "message": item["msg"]}
                                  for item in exc.errors()]}
        })

    @app.get("/api/v1/health", tags=["system"])
    def health_check():
        return {"status": "ok", "service": "resume-analyzer-api"}

    app.include_router(ResumeController.router(), prefix="/api/v1")
    app.include_router(AnalysisController.router(), prefix="/api/v1")
    return app


app = create_app()
