# TEN portal resubmission guide

This upgrade is an overlay for the existing `Resume_Analyzer_Project` repository. Extract it into the repository root; do not upload this ZIP as a replacement repository.

## Before resubmitting

1. Merge these files into the existing repository root.
2. Keep the existing `src/`, `config/skills.txt`, and desktop application files.
3. Run `python -m pip install -r api/requirements.txt`.
4. From the repository root, run `PYTHONPATH=api python -m pytest -q` (PowerShell: `$env:PYTHONPATH="api"; python -m pytest -q`).
5. Create and push a feature branch, then open a pull request into `main`.
6. Verify the GitHub branch visibly contains `docs/workflow/git-branching.md`, `.github/PULL_REQUEST_TEMPLATE.md`, and `api/app/controllers/` before resubmitting.

## Rejected task 1 — Day 1: Git Branching Workflows

Evidence in the repository:
- `docs/workflow/git-branching.md`: branch model, feature/fix/docs branch commands, conflict exercise, PR review checklist, and semantic versioning.
- `.github/PULL_REQUEST_TEMPLATE.md`: standard change, validation, evidence, and risk checklist.

Capture screenshots of the pushed feature branch, actual pull request, workflow document, and PR template. Perform and document a real conflict-resolution exercise before claiming that it was completed.

## Rejected task 2 — Day 2: Refactoring Nested Controllers

Evidence in the repository:
- `api/app/controllers/resume_controller.py`: class-based upload, list, and delete endpoints, including validation and clear HTTP errors.
- `api/app/controllers/analysis_controller.py`: class-based create, list, and retrieve analysis endpoints.
- `api/app/main.py`: controller registration under `/api/v1` and common request-validation error handling.
- `api/app/services/`, `api/app/repositories/`, and `api/app/schemas/`: separated business logic, persistence, and request/response contracts.
- `tests/test_api.py`: health, upload/analyze/history, unsupported file, missing resume, and delete tests.

Capture screenshots of the controller files, `/docs` showing the live API routes, a successful request, a rejected invalid request, and passing automated tests.

## Resubmission descriptions

### Day 1 — Git Branching Workflows

Implemented a documented Git branching workflow for the Resume Analyzer project. Added feature, fix, and documentation branch conventions, practical Git commands, a reproducible merge-conflict exercise, a pull-request review checklist, and semantic version tagging guidance. Added a GitHub pull request template covering change summaries, validation, evidence, and risks. The README explains how to install and run the project.

### Day 2 — Refactoring Nested Controllers

Refactored the Resume Analyzer backend into modular class-based FastAPI controllers. ResumeController handles resume upload, listing, and deletion; AnalysisController handles analysis creation and result retrieval. Controllers delegate parsing, analysis, and persistence to separate services and repositories. Added request validation, file-type and size checks, clear HTTP error responses, documented API routes, and automated tests for successful and invalid requests.

Do not claim the feature branch, pull request, conflict exercise, Docker runtime, or production deployment is complete until you have actually performed and verified it.
