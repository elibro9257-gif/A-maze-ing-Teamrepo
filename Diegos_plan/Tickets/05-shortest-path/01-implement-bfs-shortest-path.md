# Implement BFS Shortest-Path Solving

## Goal

Find the shortest valid route from entry to exit.

```mermaid
flowchart TD
    A[Entry] --> B[Queue]
    B --> C[Visit open neighbors]
    C --> D[Record parent]
    D --> E{Exit reached?}
    E -->|Yes| F[Rebuild path]
    E -->|No| C
```

## Work

- Start a queue at entry.
- Maintain visited coordinates.
- Store a parent for each visited coordinate.
- Move only through open walls.
- Stop at exit.
- Rebuild N/E/S/W letters.

## Acceptance Criteria

- The path starts at entry.
- The path ends at exit.
- Every step crosses an open wall.
- The path length equals BFS shortest distance.
- A no-route result raises `MazeGenerationError`.
