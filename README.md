# Intelligent Document OCR & Extraction Pipeline

Production-grade SaaS-style OCR platform built with Next.js 15, FastAPI, PostgreSQL, PaddleOCR-oriented service abstractions, and deployment-ready infrastructure.

## Architecture Summary

```mermaid
flowchart LR
  A["Next.js 15 Frontend"] --> B["FastAPI API Layer"]
  B --> C["Document Service"]
  C --> D["Local Storage Adapter"]
  C --> E["OCR Pipeline"]
  E --> F["Image Preprocessing (OpenCV/Pillow)"]
  E --> G["PaddleOCR Engine"]
  E --> H["Layout Analyzer"]
  E --> I["LLM Extraction Service"]
  I --> J["OpenAI / Gemini / Groq Providers"]
  C --> K["Confidence Engine"]
  C --> L["SQLAlchemy Repositories"]
  L --> M["PostgreSQL / Neon"]
```

## Folder Structure

```text
backend/
  app/
    api/
    core/
    models/
    repositories/
    schemas/
    services/
    workers/
  alembic/
  tests/
frontend/
  app/
  components/
  hooks/
  services/
  store/
  types/
infra/
docs/
```

## Implemented Features Checklist

- Multi-file drag-and-drop upload with MIME and size validation
- OCR preprocessing with grayscale, denoise, contrast enhancement, adaptive thresholding, and deskew
- Multi-page PDF rendering pipeline
- PaddleOCR-first extraction engine with safe fallback behavior
- Layout-aware analysis for headings, labels, values, and positional metadata
- Dynamic extraction schema support for Aadhaar, PAN, degree certificates, mark sheets, and resumes
- Weighted field confidence scoring using OCR, LLM, and validation heuristics
- Results dashboard with raw OCR text, structured JSON, confidence cards, and export actions
- Searchable document history endpoint and UI panel
- Rate limiting, CORS, env-driven secrets, sanitized local storage, and normalized persistence
- Docker, Docker Compose, Vercel/Render-friendly configs, Alembic migration, and test suites

## Tech Stack

- Frontend: Next.js 15, TypeScript, Tailwind CSS, shadcn-style components, React Query, Zustand
- Backend: FastAPI, Python 3.11+, Pydantic v2, SQLAlchemy, Alembic
- Database: PostgreSQL with Neon-ready connection config
- OCR: PaddleOCR abstraction with preprocessing pipeline
- Extraction providers: OpenAI, Gemini, Groq via common service interface

## Setup Instructions

### 1. Clone and configure

```bash
cp .env.example .env
```

Update API keys and `DATABASE_URL`.

### 2. Backend

```bash
cd backend
python -m pip install -e .[dev,ocr]
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

### 4. Docker

```bash
docker-compose up --build
```

## API Endpoints

- `POST /api/documents/process`
- `GET /api/documents`
- `GET /api/documents/{id}/result`
- `GET /health`

Swagger is available at `/docs`.

## Database Schema

### `documents`

- `id`
- `filename`
- `storage_path`
- `mime_type`
- `size_bytes`
- `status`
- `document_type`
- `search_vector`
- timestamps

### `processing_jobs`

- `id`
- `document_id`
- `status`
- `attempt_count`
- `error_message`
- `started_at`
- `completed_at`
- timestamps

### `ocr_results`

- `id`
- `document_id`
- `raw_text`
- `pages_json`
- `bounding_boxes_json`
- `average_confidence`
- timestamps

### `extracted_entities`

- `id`
- `document_id`
- `schema_name`
- `data_json`
- `confidence_json`
- `highlights_json`
- timestamps

## Testing Instructions

### Backend

```bash
cd backend
python -m pytest
```

### Frontend

```bash
cd frontend
npm run test
```

## Deployment Instructions

### Vercel

- Import `frontend/`
- Set `NEXT_PUBLIC_API_BASE_URL`
- Build command: `npm run build`

### Render or Railway

- Deploy `backend/` via Docker
- Set `DATABASE_URL`, provider API keys, `CORS_ORIGINS`, and `STORAGE_ROOT`
- Apply Alembic migrations before production traffic

### Neon PostgreSQL

- Create a database
- Copy the connection string into `DATABASE_URL`

## Screenshots Section

Add product screenshots after running the app locally:

- Landing dashboard
- Upload flow
- Extraction results
- History search

## Future Improvements

- Replace inline execution with Celery or Dramatiq workers
- Add S3-compatible storage adapter
- Improve table extraction with dedicated structure models
- Add human review workflows and audit logging
- Add provider-specific structured output parsing and retries

## Remaining Improvements

- Real provider SDK integrations are scaffolded but currently stubbed
- Highlight rendering is metadata-based and ready for visual overlay work
- OCR fallback keeps the app stable when PaddleOCR is unavailable, but production should install the optional OCR extras
