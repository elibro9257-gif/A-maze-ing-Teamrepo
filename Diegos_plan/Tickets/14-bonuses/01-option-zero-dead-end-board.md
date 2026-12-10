# Bonus Option: Zero-Dead-End Board

## Status

Optional. Start only after mandatory integration passes.

## Goal

Create a fully braided board with no dead ends.

```mermaid
flowchart TD
    A[Connected board] --> B[Find dead ends]
    B --> C[Open a protected wall]
    C --> D[Recheck 3x3 limit]
    D --> E{No dead ends?}
    E -->|No| B
    E -->|Yes| F[Braided board]
```

## Acceptance Criteria

- The maze is fully connected.
- No dead ends remain.
- Four corners and centre are open.
- Analyzer accepts `--max-dead-ends 0`.
