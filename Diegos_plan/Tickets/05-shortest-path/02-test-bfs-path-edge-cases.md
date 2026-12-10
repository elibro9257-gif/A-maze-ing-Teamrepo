# Test Shortest-Path Edge Cases

## Goal

Prevent route bugs from reaching the CLI or output writer.

## Work

Create tests for:

- Direct one-cell route.
- Winding route.
- Entry and exit in opposite corners.
- Wall-coherent maze.
- Maze with no route.
- Equal-length alternative routes.

## Diagram

```mermaid
flowchart LR
    Start[(Entry)] --> A[(A)]
    A --> B[(Exit)]
    Start --> C[(Alternative)]
    C --> B
```

## Acceptance Criteria

- One known shortest path is accepted.
- The test suite verifies path length, not only path existence.
- No wall is crossed illegally.
- The no-route test fails cleanly.
