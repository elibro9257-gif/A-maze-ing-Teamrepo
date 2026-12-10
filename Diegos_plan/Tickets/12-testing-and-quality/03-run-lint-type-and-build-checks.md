# Run Lint, Type, and Build Checks

## Goal

Meet repository quality requirements before integration.

```mermaid
flowchart LR
    A[pytest] --> B[flake8]
    B --> C[mypy]
    C --> D[python -m build]
    D --> E[Defect review]
```

## Work

- Fix `flake8` findings.
- Fix mandatory mypy findings.
- Optionally improve code until `lint-strict` passes.
- Build the package.
- Run tests in a clean environment.

## Acceptance Criteria

- `make lint` passes.
- Tests pass.
- Package build passes.
- No temporary build caches are committed.
