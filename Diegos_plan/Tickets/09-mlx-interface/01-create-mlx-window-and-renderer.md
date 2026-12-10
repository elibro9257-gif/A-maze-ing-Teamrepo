# Create the MLX Window and Maze Renderer

## Goal

Render walls, entry, exit, and the optional path in an MLX window.

```mermaid
flowchart TD
    A[Initialize MLX] --> B[Create window]
    B --> C[Generate maze]
    C --> D[Calculate cell size]
    D --> E[Draw walls]
    E --> F[Draw entry and exit]
```

## Work

- Initialize MLX.
- Create a window sized for the maze.
- Calculate one cell size from window and grid dimensions.
- Draw only closed walls.
- Draw entry and exit with distinct colors.
- Clean up resources on close.

## Acceptance Criteria

- The maze is visible in the window.
- Cell boundaries correspond to wall states.
- Entry and exit are distinguishable.
- Closing the window does not crash the process.
