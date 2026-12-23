from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.core.database import Base, get_session
from app.main import create_app


@pytest.fixture()
def client(tmp_path: Path):
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool,
    )
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    Base.metadata.create_all(bind=engine)

    def override_session():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app = create_app(init_db=False)
    app.dependency_overrides[get_session] = override_session
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


def test_health(client: TestClient):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_upload_analyze_and_history(client: TestClient):
    resume_text = b"Python developer with SQL, React, Node, MongoDB and data analysis projects."
    uploaded = client.post(
        "/api/v1/resumes",
        files={"file": ("candidate.txt", resume_text, "text/plain")},
    )
    assert uploaded.status_code == 201, uploaded.text
    resume_id = uploaded.json()["id"]

    analyzed = client.post("/api/v1/analyses", json={"resume_id": resume_id})
    assert analyzed.status_code == 201, analyzed.text
    body = analyzed.json()
    assert 0 <= body["coverage_score"] <= 100
    assert any(item["skill"] == "python" for item in body["matched_skills"])
    assert "not a hiring decision" in body["disclaimer"].lower()

    history = client.get("/api/v1/analyses")
    assert history.status_code == 200
    assert len(history.json()) == 1


def test_rejects_unsupported_file(client: TestClient):
    response = client.post(
        "/api/v1/resumes",
        files={"file": ("candidate.exe", b"not a resume", "application/octet-stream")},
    )
    assert response.status_code == 415


def test_missing_resume_returns_clear_404(client: TestClient):
    response = client.post("/api/v1/analyses", json={"resume_id": 987654})
    assert response.status_code == 404
    assert "Resume not found" in response.json()["detail"]


def test_delete_resume(client: TestClient):
    uploaded = client.post(
        "/api/v1/resumes", files={"file": ("candidate.txt", b"Python developer with enough readable resume text.", "text/plain")}
    )
    resume_id = uploaded.json()["id"]
    deleted = client.delete(f"/api/v1/resumes/{resume_id}")
    assert deleted.status_code == 204
    listed = client.get("/api/v1/resumes")
    assert listed.json() == []
