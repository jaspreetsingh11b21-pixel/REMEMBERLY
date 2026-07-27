# 0014 Groq Provider Status

## Status

Completed and live-verified on 2026-07-23.

## Delivered

- Added `LLM_PROVIDER=groq` through the existing cached
  `openai.AsyncOpenAI` client, using `GROQ_API_KEY` and
  `https://api.groq.com/openai/v1`.
- Added current Groq presets: `openai/gpt-oss-120b` for text/structured work,
  `qwen/qwen3.6-27b` for current-image understanding, and
  `whisper-large-v3-turbo` for `TRANSCRIBE_PROVIDER=groq`.
- Added Groq JSON Object Mode and model-specific reasoning controls while
  retaining schema prompting, Pydantic validation, and one strict retry.
- Kept embeddings explicit and truthful: Groq is rejected as an embedding
  provider, a blank embedding selection under Groq falls back to Qwen, and main
  text registry construction no longer requires the secondary embedding key.
- Added targeted registry/client coverage plus `scripts/check_groq.py`, an
  isolated live text/JSON smoke that imports no database, vector-store, capture,
  OSS, or API modules.
- Updated `.env.example`, the ignored local `.env`, `README.md`,
  `TECHNICAL_DESIGN.md`, and `AGENTS.md`.

## Verification Evidence

- Official Groq documentation was checked on 2026-07-23 for the compatible
  endpoint, JSON Object Mode, current model/deprecation state, vision request
  shape, and Whisper transcription endpoint.
- Source-level consistency checks confirm Groq is present in the main and
  transcription provider whitelists, absent from the embedding-provider
  whitelist, and documented across the configuration surface.
- Secret check: the tracked example contains no credential. The ignored local
  `.env` now contains a user-supplied non-empty `GROQ_API_KEY`; its value was
  neither printed nor copied into tracked files.
- A direct live request to the configured
  `https://api.groq.com/openai/v1/chat/completions` endpoint authenticated
  successfully and `openai/gpt-oss-120b` returned `GROQ_OK` with the same
  low-reasoning control used by latency-sensitive project calls.
- The first diagnostic request exposed that the smoke script's plain text call
  did not select the low-reasoning path and could exhaust its 64-token budget
  before producing visible content. The script now exercises the `router` task
  for both text and structured checks, which sends the existing
  `reasoning_effort=low` control.
- `scripts/check_groq.py` passed through the project client: text output was
  non-empty and structured output returned
  `{"provider":"groq","status":"ok"}`.
- The full suite passed in a conda environment named `Project-Memoria`:
  **188 passed, 2 deprecation warnings, 0 failed** after removal of the
  temporary dummy-rehearsal tests.
- `python -m compileall -q Blue_dream_agents scripts` passed in the same
  environment.
- Live application checks passed Groq general, time-memory, reminder, and
  daily-digest calls against real Mongo-backed application data.

## Workspace Limitation

- The source directory is not a Git checkout, so commit evidence cannot be
  produced in this workspace.
