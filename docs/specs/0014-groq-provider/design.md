# 0014 Groq Provider Design

## Provider Boundary

Groq is another target served by `openai.AsyncOpenAI`:

```text
base_url = https://api.groq.com/openai/v1
api_key  = GROQ_API_KEY
```

No Groq-specific SDK is needed. The existing client cache remains keyed by
`(base_url, api_key)`, so cleanup and request timeouts work unchanged.

## Capability Matrix

| Capability | Groq behavior |
|---|---|
| Text, routing, synthesis, judging | `openai/gpt-oss-120b` |
| Image understanding | `qwen/qwen3.6-27b` |
| Structured JSON | JSON Object Mode plus existing validation/retry |
| Embeddings | Unsupported; use Qwen, OpenAI, or Ollama |
| Speech-to-text | `whisper-large-v3-turbo` |
| Full video | Unchanged Qwen/Gemini path |
| Spatial boxes | Unchanged Qwen/Gemini path |
| Text-to-speech | Not exposed by this spec because the application TTS boundary remains unfinished |

The text preset is a Groq production model. The vision preset is Groq's current
multimodal model and is marked preview by Groq, so the model remains overridable
through `LLM_VISION_MODEL`.

## Settings

Extend only the capability selectors Groq can actually serve:

```text
LLM_PROVIDER=qwen|openai|ollama|groq
TRANSCRIBE_PROVIDER=qwen|openai|groq
GROQ_API_KEY=
GROQ_BASE_URL=https://api.groq.com/openai/v1
```

`EMBEDDING_PROVIDER` remains `qwen|openai|ollama`. A blank value normally
inherits `LLM_PROVIDER`; for `LLM_PROVIDER=groq`, it resolves to `qwen` because
Groq has no embedding endpoint and Qwen is the project's established default.
This fallback is documented rather than silently claiming Groq embeddings.

## Model Registry

Add a Groq preset and connection branch. Groq supports JSON Object Mode, so
`supports_json_object=True`; the project deliberately retains its
provider-neutral schema-in-prompt, Pydantic validation, and retry path.

`get_model_registry()` must not resolve an embedding connection while building
the text-model compatibility view. It can calculate the embedding model name
from settings without requiring that provider's key. Actual embedding calls
still use `resolve("embedding")` and enforce credentials normally.

## Reasoning Controls

Groq's text and vision presets use different reasoning-control values:

- `openai/gpt-oss-*`: use low reasoning for structured and latency-sensitive
  router/judge calls.
- `qwen/*`: disable reasoning for structured and latency-sensitive calls.

These values are sent as Groq-compatible extra request fields only when needed.
Plain synthesis calls keep the provider/model default.

## Smoke Check

`scripts/check_groq.py` loads the untracked project `.env`, forces only the
process-local main provider to Groq, clears provider caches, and performs:

1. a short text completion containing a known sentinel;
2. a JSON Object Mode completion validated by Pydantic.

It prints a compact JSON report, closes the shared clients, and returns a
non-zero exit code on missing configuration or failed checks. It imports no API,
database, vector-store, capture, or media-ingestion modules.

## Validation

```powershell
conda run -n Project-Memoria python -m pytest tests/ -q
conda run -n Project-Memoria python -m compileall -q Blue_dream_agents scripts
conda run -n Project-Memoria python scripts/check_groq.py
```

The first two commands are offline. The smoke command requires
`GROQ_API_KEY` in `.env` or the process environment.

