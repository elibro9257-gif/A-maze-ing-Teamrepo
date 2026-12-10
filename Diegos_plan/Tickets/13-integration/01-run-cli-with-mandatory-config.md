# Run the Complete CLI Workflow

## Goal

Verify configuration to output file and MLX display.

```mermaid
sequenceDiagram
    User->>CLI: python3 a_maze_ing.py config.txt
    CLI->>Config: parse
    Config->>Generator: generate
    Generator->>Writer: maze
    Writer-->>CLI: maze.txt
    CLI->>MLX: render
```

## Work

- Run the entry point with the default config.
- Verify output file creation.
- Verify MLX starts.
- Verify regenerate, path toggle, and wall-colour controls.
- Verify graceful errors for invalid config.

## Acceptance Criteria

- The CLI runs the complete workflow.
- No stage overwrites another stage's responsibilities.
- The user receives clear success or error messages.
