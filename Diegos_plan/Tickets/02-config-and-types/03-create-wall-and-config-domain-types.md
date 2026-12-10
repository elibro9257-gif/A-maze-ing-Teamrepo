# Create Config, Coordinate, Wall, and Cell Types

## Goal

Create typed structures used by parsing, generation, solving, and rendering.

```mermaid
classDiagram
    class Config {
        width
        height
        entry
        exit
        output_file
        perfect
        seed
    }

    class Coordinate {
        x
        y
    }

    class Cell {
        walls
    }

    Config --> Coordinate
```

## Work

- Define `Coordinate = tuple[int, int]`.
- Define a frozen `Config` dataclass.
- Define a `Cell` dataclass or equivalent.
- Define constants for North, East, South, and West.
- Add helpers for the opposite direction.

## Acceptance Criteria

- Types pass mypy.
- North/East/South/West bits are documented.
- Config values cannot be accidentally mutated if frozen dataclasses are used.
