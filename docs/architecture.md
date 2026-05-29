# Architecture Notes

The backend follows a layered design:

- `api/` handles HTTP contracts and request validation.
- `services/` owns orchestration, OCR preprocessing, extraction, storage, and confidence logic.
- `repositories/` isolate persistence concerns.
- `models/` define normalized SQLAlchemy entities.
- `schemas/` carry API and pipeline payloads.

The frontend is organized around product workflows:

- `app/` contains the App Router pages.
- `components/` contains dashboard and UI primitives.
- `hooks/` encapsulate React Query behavior.
- `services/` centralize API communication.
- `store/` manages UI selection and search state.
