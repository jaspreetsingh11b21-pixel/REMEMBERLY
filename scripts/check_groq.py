from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Literal

from pydantic import BaseModel


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from Blue_dream_agents.llm.client import (  # noqa: E402
    close_llm_clients,
    invoke_structured,
    invoke_text,
)
from Blue_dream_agents.llm.model_registry import (  # noqa: E402
    get_model_registry,
    resolve,
)
from Blue_dream_agents.llm.settings import (  # noqa: E402
    get_provider_settings,
    load_project_env,
)


class GroqStructuredCheck(BaseModel):
    status: Literal["ok"]
    provider: Literal["groq"]


def _configure_groq_smoke() -> None:
    load_project_env()
    configured_provider = (os.getenv("LLM_PROVIDER") or "").strip().lower()
    if configured_provider != "groq":
        os.environ.pop("LLM_TEXT_MODEL", None)
        os.environ.pop("LLM_SYNTHESIS_MODEL", None)
        os.environ.pop("LLM_VISION_MODEL", None)
    os.environ["LLM_PROVIDER"] = "groq"
    get_provider_settings.cache_clear()
    get_model_registry.cache_clear()


async def _run_smoke() -> dict[str, object]:
    _configure_groq_smoke()
    try:
        # Use the latency-sensitive router task so the shared client sends
        # Groq's low-reasoning control. Otherwise gpt-oss can spend the entire
        # small smoke-test budget on reasoning before emitting the sentinel.
        target = resolve("router")
        text = await invoke_text(
            prompt="Reply with exactly GROQ_OK and no other text.",
            model_id=target.model,
            temperature=0.1,
            max_tokens=64,
            task="router",
        )
        structured = await invoke_structured(
            prompt=(
                "Return a successful provider check. Set status to 'ok' and provider "
                "to 'groq'."
            ),
            output_model=GroqStructuredCheck,
            model_id=target.model,
            temperature=0.1,
            max_tokens=128,
            task="router",
        )
        text_ok = "GROQ_OK" in text.upper()
        return {
            "ok": text_ok and structured.status == "ok",
            "provider": target.provider,
            "model": target.model,
            "base_url": target.base_url,
            "text_check": text_ok,
            "structured_check": structured.model_dump(),
        }
    finally:
        await close_llm_clients()


def main() -> int:
    try:
        report = asyncio.run(_run_smoke())
    except Exception as exc:
        report = {
            "ok": False,
            "error": f"{type(exc).__name__}: {exc}",
        }

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report.get("ok") is True else 1


if __name__ == "__main__":
    raise SystemExit(main())
