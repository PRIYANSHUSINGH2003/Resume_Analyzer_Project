# Resume Analyzer — Engineering Upgrade

A structured upgrade of the original Python Resume Analyzer. The existing **CustomTkinter desktop application is retained**. A modular FastAPI service, lightweight browser client, PostgreSQL persistence, tests, OpenAPI contract, UML diagrams, and Docker Compose stack are added alongside it.

> **Responsible-use note:** the coverage score is a transparent keyword-coverage aid, not an employability score, hiring recommendation, or substitute for human review. Do not use this project to automatically reject applicants. Review source documents and assess candidates consistently.

## Project layout

```text
Resume_Analyzer_Project/
├── api/                         # FastAPI backend
│   ├── app/
│   │   ├── controllers/          # Class-based HTTP controllers
│   │   ├── core/                 # Singleton settings and DB session
│   │   ├── models/               # SQLAlchemy entities
│   │   ├── repositories/         # Persistence boundary
│   │   ├── schemas/              # Request/response contracts
│   │   └── services/             # Parser factory, analysis, observer events
│   ├── Dockerfile
│   └── requirements.txt
├── web/                          # Static browser client served by Nginx
├── src/                          # Existing CustomTkinter desktop client
├── config/skills.txt             # Explainable weighted skill dictionary
├── docs/architecture/            # Class, ER and sequence UML (Mermaid)
├── docs/workflow/                # Git branching and review workflow
├── openapi/openapi.yaml          # API contract
├── tests/                        # Automated API and service tests
└── docker-compose.yml            # web + API + PostgreSQL
```

## Run the existing desktop application

The original desktop UI remains available. From the repository root:

```bash
python -m pip install -r requirements.txt
python src/main.py
```

The current root `requirements.txt` is the original desktop/packaging dependency lock. For a small local Python installation, install only what the desktop app needs:

```bash
python -m pip install customtkinter openpyxl
```

## Run the API locally

Use Python 3.11 or newer:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

python -m pip install -r api/requirements.txt
# Windows PowerShell: use $env:PYTHONPATH = "api"
# macOS/Linux: export PYTHONPATH=api
uvicorn app.main:app --app-dir api --reload
```

Without `DATABASE_URL`, local development uses `sqlite:///./resume_analyzer.db`. The default skill dictionary is `config/skills.txt`.

Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Run the full Docker Compose stack

Install Docker Desktop and ensure its Linux containers engine is running. From the repository root:

```bash
docker compose up --build
```

Then open:

- Browser client: <http://localhost:8080>
- API docs: <http://localhost:8080/docs>
- API health: <http://localhost:8080/api/v1/health>

Stop the stack with:

```bash
docker compose down
```

Stop and remove the PostgreSQL volume (this permanently deletes local database data) with:

```bash
docker compose down -v
```

The PostgreSQL data volume is named `postgres_data` and survives ordinary `docker compose down`.

## API endpoints

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/v1/health` | Health check |
| `POST` | `/api/v1/resumes` | Upload TXT, PDF or DOCX resume |
| `GET` | `/api/v1/resumes` | List stored resume metadata |
| `DELETE` | `/api/v1/resumes/{resume_id}` | Delete a resume and its analyses |
| `POST` | `/api/v1/analyses` | Analyze a stored resume by `resume_id` |
| `GET` | `/api/v1/analyses` | List recent analysis results |
| `GET` | `/api/v1/analyses/{analysis_id}` | Fetch one analysis |

Uploads are limited to 5 MiB. The API checks extension, declared content type, basic file signature where applicable, and extracted text. The API stores extracted text in PostgreSQL so analyses can be repeated; treat the database as sensitive personal data. The delete endpoint removes the resume and its linked analysis records.

## Scoring method

`coverage_score` is calculated as:

```text
sum(weights for detected configured skills)
---------------------------------------------  × 100
sum(weights for all configured skills)
```

A skill is counted at most once per resume using case-insensitive word-boundary matching. `matched_skills` and `missing_skills` show the evidence behind the number. Edit `config/skills.txt` to change terms and weights. This is a configurable keyword coverage measure; it does not understand context, proficiency, seniority, false positives, or candidate potential.

## Tests

```bash
python -m pip install -r api/requirements.txt
python -m pytest -q
```

Tests use an in-memory SQLite database and do not require Docker or a running PostgreSQL instance.

## Engineering task mapping (TEN)

1. **Git branching workflows:** `docs/workflow/git-branching.md` gives the branch, conflict-resolution, PR review, and semantic-version tagging workflow. `.github/PULL_REQUEST_TEMPLATE.md` standardizes reviews. Use a real feature branch and PR when applying this bundle.
2. **Structural design patterns:** `Settings` is a thread-safe Singleton; `ParserFactory` selects TXT/PDF/DOCX parser implementations; `EventBus` publishes `analysis.completed` events to observer subscribers.
3. **Refactoring nested controllers:** class-based `ResumeController` and `AnalysisController` delegate validation, parsing, analysis, and persistence to separate services/repositories. API errors are explicit and consistent.
4. **UML mapping:** class, entity-relationship, and upload-to-analysis sequence diagrams are in `docs/architecture/`.
5. **OpenAPI contracts:** `openapi/openapi.yaml` documents paths, path variables, multipart upload, request/response schemas, and error responses. FastAPI also serves the runtime schema at `/openapi.json`.
6. **Docker Compose:** `docker-compose.yml` orchestrates the browser client (Nginx), FastAPI API, and PostgreSQL with health checks and dependency conditions.

## Security and data handling

- No API keys or production passwords are committed. Change the development database credentials before deploying anywhere shared.
- Upload size and type are validated. User filenames are never used as disk paths; files are parsed in memory and only metadata plus extracted text are stored.
- Resume text and names are sensitive. Use TLS, access control, backups with encryption, retention limits, and restricted database access before exposing this service publicly.
- The included local Compose credentials are for local development only. Do not deploy them unchanged.
- Add malware scanning and document-content sanitization before accepting files from untrusted public users.
- Avoid logging resume content, email addresses, phone numbers, or other candidate personal information.
- This starter creates SQL tables on API startup for local evaluation. Use Alembic migrations and a managed secret store for production.

## Existing repository cleanup note

The original repository currently contains generated PyInstaller build/dist artifacts, bytecode, sample resume files, and generated reports/logs. `.gitignore` in this bundle prevents new generated files from being added, but it does **not** remove already tracked files or erase them from Git history. Review the existing `src/build/`, `src/dist/`, `src/__pycache__/`, `resumes/`, and `output/` contents. Remove personal/sample documents and generated binaries from Git with a separate, reviewed commit; rotate or redact any sensitive information that was ever committed publicly.
