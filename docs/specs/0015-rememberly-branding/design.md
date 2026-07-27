# 0015 Rememberly Branding Design

## Naming Boundary

`Rememberly` is the experience name. `Project Memoria` remains the repository,
architecture, database, media, and historical submission identity.

This is a copy-only migration. It does not rename files, Python symbols,
database collections, local-storage keys, deep-link schemes, provider settings,
bucket names, or credential identifiers.

## UI Surfaces

Update:

- `UI/index.html`
- `UI/public/manifest.webmanifest`
- `UI/public/sw.js`
- visible and accessibility copy under `UI/src/`

The existing icon assets remain valid until a separate visual-brand request
supplies or approves a new logo.

## Backend Surfaces

Update notification and caregiver alert titles, assistant system prompts, and
the FastAPI title. Keep `JeevesResponse` and related internal symbol names
unchanged because they are code contracts rather than visible branding.

## Documentation

Lead the README with `Rememberly` and explain that it is the patient-facing name
for Project Memoria. Preserve historical sections and technical identifiers
verbatim when changing them would misrepresent evidence or break setup.

## Validation

```powershell
conda run -n Project-Memoria python -m pytest tests/ -q
cd UI
npm run build
```

The UI package does not currently define a separate test script, so its
automated validation is the Vite production build. A source audit distinguishes
active visible copy from intentional stable and historical identifiers.
