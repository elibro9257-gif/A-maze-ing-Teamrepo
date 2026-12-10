# Bonus Option: Multiple Maze Algorithms

## Status

Optional. Start only after mandatory integration passes.

## Goal

Let configuration choose among multiple generation algorithms.

```mermaid
flowchart TD
    Config[ALGORITHM key] --> Choice{Algorithm}
    Choice -->|backtracker| A[Recursive backtracker]
    Choice -->|other| B[Second algorithm]
    A --> Validate[Common validation]
    B --> Validate
```

## Work

- Add a common strategy interface.
- Add a second deterministic algorithm.
- Add `ALGORITHM` configuration.
- Validate the selected algorithm.
- Document why each algorithm differs.

## Acceptance Criteria

- Invalid algorithm names produce a clear error.
- Each algorithm returns the same reusable maze model.
- Both algorithms pass shared validation.
