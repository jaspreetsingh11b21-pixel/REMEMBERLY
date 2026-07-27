# 0017 Submission Package Status

## Status

Completed on 2026-07-23 for the clean submission archive.

## Delivered

- Deleted the ignored local `.env` containing the user-supplied Groq credential
  without displaying or copying its value.
- Stopped and auto-removed the temporary application container that retained a
  copy of the environment.
- Preserved the credential-free `.env.example`; all credential fields are blank
  or documented placeholders.
- Added a submission-ZIP quick start to the README covering conda setup,
  MongoDB, Groq configuration, UI build, backend launch, checks, semantic
  embedding requirements, and the normal camera capture pipeline.
- Removed `UI/node_modules`, Python/test caches, and test-generated `Storage`
  data after the exact cleanup targets were re-authorized.
- Removed the temporary synthetic seed/checker, its tests/spec, and its video
  guide at the user's request. Normal startup never inserts data.
- Cleared the isolated MongoDB so the normal application begins with zero
  events, summaries, facts, reminders, alerts, proactive messages, and
  conversations.
- Produced a single-root `Rememberly/` archive containing source, tests,
  current documentation, the prebuilt PWA, model weights, and demo evidence.

## Archive Exclusions

- `.env` and credential/auth artifacts.
- `.agents`, `AGENTS.md`, `skills-lock.json`, and `docs/archive`.
- `UI/node_modules`, Python/test caches, runtime `Storage`, logs, temporary
  files, local editor/OS files, and prior archives.

## Verification Evidence

- Before packaging, the full suite passed in the required conda environment:
  **188 passed, 2 deprecation warnings, 0 failed**.
- Python compile validation and the Vite 8.1.5 production build passed.
- A direct MongoDB count check confirmed all normal data collections are empty.
- The restored staging tree contains 219 files and is approximately 18 MB
  uncompressed.
- Required-file checks passed for `.env.example`, `README.md`,
  `requirements.txt`, `UI/dist/index.html`, and
  `Capture/trained-weights/best.pt`.
- Staged filename checks found no `.env`, private-key file, credential JSON,
  token pickle, cache, `node_modules`, runtime `Storage`, or agent-metadata
  directory.
- A content scan found no Groq/OpenAI/Google/AWS live-token pattern or embedded
  private-key header. The final archive is inspected and scanned again after
  creation.
- Final restored ZIP size: **15,739,027 bytes**.
- Final restored ZIP SHA-256:
  `ac947bf5d24ac07da481ee9ea44d55d740f06b02f72acb0c47b157001fc69a6a`.
- The authoritative SHA-256 checksum is stored beside the ZIP rather than
  inside it, because an archive cannot contain its own stable checksum.

## Workspace Limitation

- The source directory is not a Git checkout, so a spec-specific commit cannot
  be produced.
