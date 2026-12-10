# Validate Perfect-Maze Invariants

## Goal

Prove that a generated perfect maze has no cycles or isolated active cells.

```mermaid
flowchart TD
    A[Generated maze] --> B[Check connectivity]
    B --> C[Count edges]
    C --> D{Edges equal cells minus 1?}
    D -->|Yes| E[Perfect]
    D -->|No| F[Generation error]
```

## Work

- Run BFS or DFS to verify all active cells are reachable.
- Count graph edges from open walls.
- Verify edge count equals visited cells minus one.
- Check shared-wall coherence.
- Check no 3×3 open area.

## Acceptance Criteria

- Graph validation rejects cycles.
- Graph validation rejects isolated active cells.
- Every shared wall agrees.
- Invalid perfect mazes raise `MazeGenerationError`.
