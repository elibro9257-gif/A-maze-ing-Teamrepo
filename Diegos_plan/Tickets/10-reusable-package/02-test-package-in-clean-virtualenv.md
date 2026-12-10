# Test mazegen in a Clean Virtual Environment

## Goal

Verify the package works outside the repository.

```mermaid
sequenceDiagram
    User->>Build: build package
    Build-->>User: wheel or archive
    User->>Venv: pip install artifact
    Venv->>mazegen: import MazeGenerator
    mazegen-->>Venv: generate and solve maze
```

## Work

- Create a clean virtual environment.
- Install build tools.
- Install the generated artifact.
- Import `MazeGenerator`.
- Generate a maze and retrieve a solution.

## Acceptance Criteria

- Installation succeeds.
- Public imports work.
- Basic generation works.
- Package documentation example works unchanged.
