# Implement the Recursive Backtracker

## Goal

Generate a fully connected perfect-maze spanning tree.

```mermaid
flowchart TD
    A[Choose start] --> B[Mark visited]
    B --> C[Find unvisited neighbors]
    C --> D{Any neighbor?}
    D -->|Yes| E[Pick seeded neighbor]
    E --> F[Open shared wall]
    F --> B
    D -->|No| G[Backtrack]
```

## Work

- Initialize all walls closed.
- Choose a deterministic starting cell.
- Maintain a visited set.
- Recursively or iteratively visit unvisited neighbours.
- Remove the shared wall for each new edge.
- Make the seed affect neighbor choice.

## Acceptance Criteria

- Every cell is visited in reachable grids.
- One shared wall is opened for each new visited cell.
- There are no unvisited cells.
- The result is reproducible from the seed.
