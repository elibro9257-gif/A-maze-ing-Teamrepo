# Bonus Option: Animate Maze Generation

## Status

Optional. Start only after mandatory integration passes.

## Goal

Display maze generation one step at a time in MLX.

```mermaid
flowchart TD
    A[Generate step list] --> B[Render initial maze]
    B --> C[Apply next step]
    C --> D[Render update]
    D --> E{More steps?}
    E -->|Yes| C
    E -->|No| F[Final maze]
```

## Work

- Record or yield generation steps.
- Integrate the steps with the MLX event loop.
- Add pause or animation-speed control if useful.
- Keep final generation identical to non-animated output.

## Acceptance Criteria

- Animation does not alter the final maze.
- Repeated regeneration remains usable.
- Animation can be disabled or completed quickly.
