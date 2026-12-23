# TEN Software Engineering — submission notes

Use the same repository URL for each task after the upgrade has been applied and pushed. Replace the branch/PR details with the real GitHub links created by you; do not invent review evidence.

## Task 1 — Git Branching Workflows

**Description for the submission form:**

Implemented a documented feature-branch workflow for the Resume Analyzer project. The workflow defines `main`, `feature/*`, `fix/*`, and `docs/*` branches, includes practical commands for creating and publishing a feature branch, documents a reproducible merge-conflict exercise, and provides pull-request review and semantic-version tagging checklists. The project README documents installation and execution commands.

**Evidence to capture:** GitHub feature branch page, actual pull request with changed files, a conflict-resolution commit from the lab, and the README run instructions. A written workflow is not a substitute for a real PR; create the PR in GitHub after pushing the feature branch.

## Task 2 — Structural Design Patterns

**Description for the submission form:**

Added three structural application patterns to the resume-analysis service: a thread-safe Singleton for shared application settings, a Factory that selects TXT/PDF/DOCX parser implementations based on the uploaded file extension, and an Observer-based event bus that emits analysis-completed events without exposing candidate resume text. The patterns are used by the service rather than existing only as disconnected examples.

**Evidence to capture:** `api/app/core/config.py`, `api/app/services/resume_parser.py`, `api/app/services/events.py`, and a successful analysis response.

## Task 3 — Refactoring Nested Controllers

**Description for the submission form:**

Introduced separate class-based Resume and Analysis controllers and moved persistence into repositories, parsing into a parser service, and scoring into an analysis service. The request boundary validates filename, extension, content type, file size, file signature, extracted text, and request identifiers. Invalid inputs return explicit HTTP status codes and readable error messages.

**Evidence to capture:** Controller/repository files and API requests showing successful upload plus validation failures such as unsupported extension and missing resume ID.

## Task 4 — UML Architecture Mapping

**Description for the submission form:**

Documented the system architecture using three UML-style Mermaid diagrams: a class diagram showing controller/service/repository boundaries and design-pattern relationships, an entity-relationship diagram showing Resume-to-Analysis cardinality, and a sequence diagram mapping upload, parsing, persistence, analysis, event notification, and response flow.

**Evidence to capture:** Render `docs/architecture/class-diagram.mmd`, `er-diagram.mmd`, and `sequence-diagram.mmd` in a Mermaid-compatible Markdown preview or GitHub view.

## Task 5 — OpenAPI Spec Contracts

**Description for the submission form:**

Added an OpenAPI 3.1.1 contract covering the health, resume upload/list/delete, and analysis create/list/get endpoints. The contract defines multipart upload requirements, path variables, query limits, request bodies, response objects, status codes, and validation/not-found errors. Automated API tests cover the principal happy paths and input failures.

**Evidence to capture:** `openapi/openapi.yaml`, `/docs`, `/openapi.json`, and passing test output.

## Task 6 — Docker-Compose Stack Orchestrate

**Description for the submission form:**

Added a Docker Compose stack with three services: a browser client served by Nginx, a FastAPI backend, and PostgreSQL. The database has a readiness health check; the API waits for the database health check and exposes its own health endpoint; the frontend waits for the API to become healthy. PostgreSQL data is persisted in a named volume.

**Evidence to capture:** `docker compose ps` with all three services healthy/running, browser UI at `http://localhost:8080`, API docs at `/docs`, and successful API tests.

## Before submitting

- Push the feature branch and open a real PR; add actual commit and PR links to your notes.
- Run `PYTHONPATH=api python -m pytest -q` from the repository root (PowerShell: `$env:PYTHONPATH="api"; python -m pytest -q`).
- Run `docker compose up --build` and capture the real running stack.
- Remove personal candidate resume files and generated artifacts from the public repository in a separate reviewed cleanup commit.
- Never upload a real candidate resume as screenshot evidence. Use synthetic test data.
