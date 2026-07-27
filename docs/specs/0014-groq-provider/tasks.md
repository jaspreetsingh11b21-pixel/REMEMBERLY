# 0014 Groq Provider Tasks

## Prerequisites

- [x] Inspect `docs/FEATURE_STATUS.md` and the existing provider contracts.
- [x] Verify Groq's current OpenAI-compatible endpoint, structured-output mode,
  model availability/deprecations, vision support, speech-to-text support, and
  absence of an embeddings endpoint against official Groq documentation.

## Implementation

- [x] Extend provider settings with Groq selection, endpoint, key, and
  transcription support.
- [x] Add Groq model presets, connection resolution, JSON Object Mode, and
  embedding-provider separation.
- [x] Extend the shared client for Groq chat and transcription request shapes.
- [x] Add the isolated `scripts/check_groq.py` live smoke command.
- [x] Add targeted registry and client tests.
- [x] Update `.env.example`, `README.md`, `TECHNICAL_DESIGN.md`, and `AGENTS.md`.
- [x] Create a gitignored local `.env` Groq profile with blank credential slots.

## Validation

- [x] Run the full pytest suite in the `Project-Memoria` conda environment.
- [x] Run compile validation in the `Project-Memoria` conda environment.
- [x] Run the live Groq smoke with a real `GROQ_API_KEY`.

## Wrap-Up

- [x] Record available verification evidence and blockers in `status.md`.
- [x] Update `docs/FEATURE_STATUS.md`.
- [ ] Commit the completed spec separately when working in a Git checkout.
