# Create the Maze and Cell Model

## Goal

Represent a rectangular wall-based maze in a reusable module.

```mermaid
flowchart LR
    Maze[Maze] --> Grid[2D cells]
    Grid --> C1[Cell with wall bits]
    Grid --> C2[Cell with wall bits]
    Grid --> C3[Cell with wall bits]
```

## Work

- Create a `Maze` class or dataclass.
- Store `width`, `height`, `entry`, `exit`, and cells.
- Initialize every cell with all four walls closed.
- Reject coordinates outside bounds.
- Provide methods to inspect and change walls.

## Acceptance Criteria

- Every cell has a 0–15 wall mask.
- Grid dimensions match configuration.
- Invalid coordinates raise a domain exception.
- The model can be used without the CLI.
