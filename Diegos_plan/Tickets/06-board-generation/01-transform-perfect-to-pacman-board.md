# Transform the Perfect Maze into a Pac-Man Board

## Goal

Add loops and open corridors while preserving full connectivity.

```mermaid
flowchart TD
    A[Perfect maze] --> B[Open corners]
    B --> C[Open centre]
    C --> D[Open internal walls]
    D --> E[Validate board]
```

## Work

- Start with recursive-backtracker output.
- Open enough internal walls to create at least two independent routes.
- Do not remove walls needed for required corners or centre.
- Respect the seeded random source.
- Reject results that remain equivalent to a perfect maze.

## Acceptance Criteria

- Every active cell is reachable.
- The graph has multiple cycles.
- The final result is reproducible.
- One wall removal alone is rejected.
