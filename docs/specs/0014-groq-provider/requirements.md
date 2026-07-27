# 0014 Groq Provider Requirements

## Goal

Add GroqCloud as a hot-swappable provider for Memoria's main text, structured
JSON, and image-understanding calls without introducing a second SDK. Add Groq
speech-to-text routing and a focused live smoke command that never touches
MongoDB, ChromaDB, or patient data.

## Functional Requirements

- `LLM_PROVIDER=groq` routes text, router, synthesis, judge, and vision calls
  through Groq's OpenAI-compatible endpoint.
- `GROQ_API_KEY` is required for a resolved Groq task and
  `GROQ_BASE_URL` defaults to `https://api.groq.com/openai/v1`.
- Groq model presets use current, non-retired model IDs:
  `openai/gpt-oss-120b` for text/synthesis and
  `qwen/qwen3.6-27b` for vision.
- Groq structured calls use JSON Object Mode and retain the shared Pydantic
  validation plus one strict retry.
- `TRANSCRIBE_PROVIDER=groq` uses the existing OpenAI-compatible audio
  transcription path with `whisper-large-v3-turbo`.
- The shared OpenAI-compatible client accepts Groq targets and reuses its
  existing client cache, timeouts, and shutdown behavior.
- Groq remains unavailable for embeddings because GroqCloud does not expose an
  embeddings capability. When `LLM_PROVIDER=groq` and
  `EMBEDDING_PROVIDER` is blank, the project retains its Qwen embedding default;
  users can explicitly select `qwen`, `openai`, or `ollama`.
- General Groq-backed routes must not require the secondary embedding
  provider's API key merely to construct the text model registry. Semantic
  retrieval continues to degrade safely if its separately configured embedding
  provider is unavailable.
- `scripts/check_groq.py` performs isolated live text and structured-output
  checks. It must not initialize MongoDB, ChromaDB, camera capture, OSS, or
  patient-facing services.
- `.env.example`, `README.md`, `TECHNICAL_DESIGN.md`, and `AGENTS.md` document
  the Groq profile, its capability boundaries, and the smoke command.

## Technical Constraints

- Keep using the pinned `openai` SDK; do not add the Groq SDK.
- Preserve all existing provider defaults and stable API response contracts.
- Keep video on Qwen/Gemini and spatial grounding on Qwen/Gemini.
- Never write a real Groq key to tracked files.
- Keep patient-facing error responses fixed and reassuring; provider details
  belong only in server logs or the developer smoke command.

## Acceptance Criteria

- Registry tests cover Groq endpoint/key resolution, current model presets,
  secondary-embedding behavior, missing-key errors, and Groq transcription.
- Client tests cover Groq JSON Object Mode, provider-specific reasoning
  controls, and OpenAI-compatible transcription payloads.
- The full offline pytest suite and compile check pass in the
  `Project-Memoria` conda environment.
- With a real `GROQ_API_KEY`, `scripts/check_groq.py` reports successful text and
  structured checks without accessing MongoDB or ChromaDB.

