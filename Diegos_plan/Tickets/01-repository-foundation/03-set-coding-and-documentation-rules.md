# Add Coding and Documentation Conventions

## Goal

Establish consistent type hints, exception handling, and documentation patterns.

## Work

- Configure flake8.
- Configure mypy.
- Define custom exception classes for configuration and generation.
- Create a small module template containing PEP 257 docstrings.
- Decide one exception style: functions raise domain exceptions; `a_maze_ing.py` catches and presents them.
- Use context managers for file operations.

## Exceptions to Introduce

```text
ConfigError
MazeSizeError
MazeGenerationError
OutputWriteError
```

## Acceptance Criteria

- Public functions and classes have type hints.
- Public functions and classes have docstrings.
- Invalid input is intended to raise a domain exception rather than a raw `KeyError`, `IndexError`, or `ValueError`.
- The entry point does not expose a traceback for expected user errors.
