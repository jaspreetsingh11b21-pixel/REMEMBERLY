# 0017 Submission Package Design

## Workspace Cleanup

Delete only confirmed private or generated paths:

- `.env`;
- `.pytest_cache`;
- package-level `__pycache__` directories;
- `UI/node_modules`;
- `Storage`, which currently contains only test-generated media and Chroma
  fixtures.

The source workspace keeps `UI/dist` so the extracted submission can serve the
Rememberly PWA immediately. It also keeps `Capture/trained-weights/best.pt`
because live fall detection depends on that file.

## Archive Boundary

Build a fresh archive with a single `Rememberly/` root. Exclude:

- local agent metadata (`.agents`, `AGENTS.md`, `skills-lock.json`);
- historical pre-rebuild material (`docs/archive`);
- ignored credentials and local editor/OS artifacts;
- dependency folders, caches, logs, runtime data, and prior archives.

Current technical design, feature evidence, tests, scripts, demo media, backend,
capture code, PWA source/build, model weights, license, and dependency manifests
remain included.

## Verification

1. Validate tests, compilation, and the PWA build before cleanup.
2. Remove confirmed disposable paths.
3. Scan cleaned source names and content without printing credential values.
4. Create the ZIP from an explicit staged `Rememberly/` directory.
5. Inspect archive entries and extracted content for exclusions and secret
   patterns.
6. Record archive size, checksum, and evidence.
