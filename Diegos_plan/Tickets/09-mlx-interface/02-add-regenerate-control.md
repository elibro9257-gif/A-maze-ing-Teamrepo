# Add the Regenerate Maze Control

## Goal

Let the user generate a fresh maze at runtime.

```mermaid
sequenceDiagram
    User->>MLX: Press regenerate key
    MLX->>Generator: generate()
    Generator-->>MLX: New Maze
    MLX->>Window: Re-render
```

## Work

- Bind one clear keyboard key.
- Call `MazeGenerator.generate()` or a factory method.
- Clear old path and wall rendering state.
- Re-render the new maze.
- Print or display the active seed if useful.

## Acceptance Criteria

- Repeated key presses generate a new result.
- Old walls never remain after re-rendering.
- Entry and exit remain from configuration.
- The operation is handled without exceptions.
