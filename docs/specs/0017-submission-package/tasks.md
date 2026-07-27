# 0017 Submission Package Tasks

## Preparation

- [x] Inspect the feature ledger, repository instructions, top-level sizes,
  ignored paths, credential filenames, and secret-pattern file matches.
- [x] Read the completed spec documents before implementation.

## Implementation

- [x] Update README with clean ZIP setup and run instructions.
- [x] Remove the local credential file and stop the credential-bearing
  application container.
- [x] Delete generated/runtime debris from the source workspace after the user
  re-authorized the exact cleanup targets.
- [x] Create a single-root submission ZIP with explicit exclusions.

## Validation

- [x] Confirm the source has no local credential and the staging tree has no
  caches, dependencies, or runtime data.
- [x] Scan source and archive for common live-secret patterns.
- [x] Inspect archive entries and verify required run files are present.
- [x] Record the archive checksum and size in an adjacent checksum file.

## Wrap-Up

- [x] Record exact evidence in `status.md`.
- [x] Update `docs/FEATURE_STATUS.md`.
- [ ] Commit separately when working in a Git checkout.
