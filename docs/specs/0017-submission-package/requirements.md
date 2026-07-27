# 0017 Submission Package Requirements

## Goal

Produce a clean Rememberly source ZIP that contains no local credentials or
runtime/test debris and includes accurate, beginner-friendly run instructions.

## Functional Requirements

- Remove the local `.env` containing user credentials.
- Preserve `.env.example` with blank or placeholder credential values.
- Remove generated dependency folders, Python/test caches, and runtime test
  media from the workspace.
- Preserve application source, tests, the prebuilt PWA, fall-detection weights,
  documentation, and demo evidence required to run or assess the project.
- Update the README with a submission ZIP quick start for Groq, MongoDB, UI
  build, backend launch, the normal capture pipeline, and optional capabilities.
- Produce one ZIP with a single top-level `Rememberly/` directory.

## Safety Requirements

- Never print or copy a credential value.
- Scan both the cleaned source and final archive for common live-secret
  patterns.
- Exclude local agent metadata, historical planning archives, caches,
  dependencies, runtime data, and the ZIP itself from the submission archive.
- Do not remove source or assets that are required for advertised runtime
  functionality.

## Acceptance Criteria

- The source no longer contains `.env`, caches, `UI/node_modules`, or runtime
  `Storage` test output.
- README setup instructions work from the extracted ZIP.
- The PWA production build and full Python suite still pass before packaging.
- The final ZIP contains no `.env`, secret-like token, cache, `node_modules`, or
  runtime-data entry.
