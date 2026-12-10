# Create the MazeGenerator Public API

## Goal

Create the reusable class that future projects will import.

```mermaid
classDiagram
    class MazeGenerator {
        +width
        +height
        +entry
        +exit
        +perfect
        +seed
        +generate()
        +solve()
        +to_hex_rows()
        +validate()
    }
```

## Work

- Create `MazeGenerator`.
- Constructor parameters: width, height, entry, exit, perfect, optional seed.
- Generate and retain a `Maze`.
- Expose generated cells.
- Expose a solution API.
- Add PEP 257 documentation.

## Acceptance Criteria

- Construction succeeds only for valid parameters.
- `generate()` returns a maze-like object.
- `solve()` returns a valid path.
- The public API has no dependency on `argparse` or file output.
