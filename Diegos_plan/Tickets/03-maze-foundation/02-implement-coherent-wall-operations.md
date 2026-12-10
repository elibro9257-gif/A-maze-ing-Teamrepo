# Implement Coherent Wall Operations

## Goal

Ensure any wall change updates both adjacent cells.

```mermaid
flowchart LR
    A[(1,1)] <-- East/West --> B[(2,1)]
```

## Work

- Implement `open_wall(x, y, direction)`.
- Implement `close_wall(x, y, direction)`.
- Implement `is_open(x, y, direction)`.
- Find the neighbor coordinate.
- Apply the opposite direction to the neighbor.
- Reject attempts to open across an external border.
- Do not silently modify an invalid maze.

## Acceptance Criteria

- Opening east in A opens west in B.
- Closing east in A closes west in B.
- Border operations are handled explicitly.
- Shared walls never disagree after repeated operations.
