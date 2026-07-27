# 0015 Rememberly Branding Requirements

## Goal

Adopt **Rememberly** as the patient-facing product name across the PWA,
notifications, alerts, and assistant prompts while preserving Project Memoria's
internal identifiers and stable storage/API contracts.

## Functional Requirements

- The installed PWA name, browser title, header brand, welcome message, chat
  labels, empty states, safety copy, reminder copy, and connection errors use
  `Rememberly`.
- Web Push and service-worker fallback notifications use `Rememberly`.
- Caregiver-facing alert titles use `Rememberly`.
- The FastAPI documentation title and assistant-facing system prompts use
  `Rememberly`.
- The README introduces the product as `Rememberly`, built from Project Memoria,
  and current operational instructions use the new patient-facing name.

## Contracts To Preserve

- Python package and module paths under `Blue_dream_agents/`.
- MongoDB database and collection names.
- `memoria://` deep links.
- `memoria-conversation-session` browser storage key, so existing sessions
  survive the branding change.
- The `memoria` OSS bucket default and VAPID contact address.
- Existing endpoint paths, request/response shapes, environment variable names,
  test names, spec history, archived documentation, and historical hackathon
  evidence.

## Acceptance Criteria

- Current UI and backend patient/caregiver strings no longer display `Memoria`
  or `Jeeves` as the active assistant name.
- Intentional internal and historical `memoria`/`Memoria` references remain
  unchanged.
- The PWA build and relevant automated tests pass in the required development
  environment.

