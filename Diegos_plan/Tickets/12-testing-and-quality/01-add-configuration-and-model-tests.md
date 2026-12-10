# Add Configuration and Model Tests

## Goal

Test parsing and the core data model before testing generation.

```mermaid
flowchart TD
    Input[Config text] --> Parser
    Parser --> Valid[Valid Config]
    Parser --> Invalid[ConfigError]
    Maze[Wall operation] --> Coherence[Two adjacent cells agree]
```

## Work

- Test all mandatory keys.
- Test comments and blank lines.
- Test malformed and duplicate keys.
- Test coordinate conversion and bounds.
- Test wall opening and closing coherence.

## Acceptance Criteria

- Invalid input never produces an unhandled exception.
- Shared wall operations pass.
- Tests run with `pytest`.
