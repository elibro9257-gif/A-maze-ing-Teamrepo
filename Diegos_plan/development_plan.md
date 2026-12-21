# A-Maze-Ing Development Plan

**Selected visual approach:** graphical MLX display

This plan follows the subject requirements in implementation order. Mandatory phases come first. Optional bonuses are isolated so they cannot block the core project.

hello
---


## 1. Delivery Map

```mermaid
flowchart TD
    A[Subject and repository review] --> B[Development environment and project structure]
    B --> C[Configuration and validated input model]
    C --> D[Reusable maze data model]
    D --> E[Perfect maze generator]
    E --> F[BFS shortest-path solver]
    F --> G[Non-perfect Pac-Man board generator]
    G --> H[42 pattern integration]
    H --> I[Hexadecimal output writer]
    I --> J[MLX visual interface]
    J --> K[Package mazegen]
    K --> L[Documentation and license]
    L --> M[Automated and peer-style validation]
    M --> N[Mandatory delivery]
    N --> O{Bonus features}
    O -->|Selected| P[Zero dead-ends or multiple algorithms or animation]
    O -->|Skipped| Q[Final review]
```

---

## 2. Development Phases

```mermaid
gantt
    title A-Maze-Ing Development Schedule
    dateFormat YYYY-MM-DD
    axisFormat %d %b

    section Foundation
    Environment and structure           :a1, 2026-12-10, 1d
    Configuration and validation        :a2, after a1, 2d
    Maze and wall data model            :a3, after a1, 2d

    section Core Generation
    Recursive backtracker               :b1, after a2 a3, 3d
    Perfect-mode invariants             :b2, after b1, 2d
    BFS shortest path                   :b3, after b1, 2d

    section Board Mode
    Non-perfect route generation        :c1, after b2 b3, 3d
    Corners and centre openings         :c2, after c1, 1d
    Connectivity and open-area checks   :c3, after c2, 2d

    section Output and Display
    42 pattern                          :d1, after c3, 2d
    Hexadecimal and metadata writer     :d2, after d1, 2d
    MLX renderer and controls           :d3, after d2, 3d

    section Delivery
    Reusable package                    :e1, after d3, 2d
    README license Makefile and lint    :e2, after d3, 2d
    Tests and defect review             :e3, after e1 e2, 3d
    Bonus implementation                :e4, after e3, 3d
```

---

## Phase 1 - Repository and Development Environment

### Objectives

- Replace the empty repository state with a runnable Python 3.10+ project.
- Establish formatting, typing, testing, build, and lint conventions.
- Create the minimum project structure before implementing algorithms.

### Proposed structure

```mermaid
flowchart LR
    Root[Repository root]

    Root --> Main[a_maze_ing.py]
    Root --> Config[config.txt]
    Root --> Package[mazegen/]
    Root --> Tests[tests/]
    Root --> Build[pyproject.toml]
    Root --> Make[Makefile]
    Root --> Readme[README.md]
    Root --> License[LICENSE.md]
    Root --> Ignore[.gitignore]

    Package --> Init[__init__.py]
    Package --> Generator[maze_generator.py]
    Package --> Model[models.py]
```

### Files and deliverables

| File or directory | Responsibility |
|---|---|
| `a_maze_ing.py` | CLI entry point and error presentation |
| `mazegen/` | Reusable maze-generation package |
| `mazegen/maze_generator.py` | Public `MazeGenerator` class |
| `mazegen/models.py` | Wall, cell, coordinate, and maze types |
| `config.txt` | Default repository configuration |
| `tests/` | Unit and integration tests |
| `Makefile` | Install, run, debug, clean, and lint commands |
| `pyproject.toml` | Package metadata and build configuration |

### Makefile target

```text
install
run
debug
clean
lint
lint-strict
```

### Engineering rules

- Use `venv` for dependency isolation.
- Add type hints to public and internal functions where applicable.
- Add PEP 257 docstrings to classes and functions.
- Catch known configuration, I/O, and generation exceptions at the CLI boundary.
- Never allow an invalid configuration to produce a traceback.
- Keep caches and virtual environments out of Git through `.gitignore`.

### Exit criteria

- The repository runs on Python 3.10 or later.
- `make lint` is correctly configured.
- `config.txt` exists.
- Required modules can be imported.

---

## Phase 2 - Configuration and Domain Types

### Configuration parser

```mermaid
flowchart TD
    Read[Read one argument] --> Exists{File exists?}
    Exists -->|No| Error1[Print clear file error]
    Exists -->|Yes| Parse[Parse KEY=VALUE lines]
    Parse --> Comments[Ignore comments and blanks]
    Comments --> Required{Required keys present?}
    Required -->|No| Error2[Print missing-key error]
    Required -->|Yes| Validate[Validate types and ranges]
    Validate --> Valid{Configuration valid?}
    Valid -->|No| Error3[Print configuration error]
    Valid -->|Yes| Config[Immutable Config object]
```

### Mandatory keys

| Key | Validation |
|---|---|
| `WIDTH` | Integer greater than zero |
| `HEIGHT` | Integer greater than zero |
| `ENTRY` | `x,y`, integer, inside bounds |
| `EXIT` | `x,y`, integer, inside bounds, different from entry |
| `OUTPUT_FILE` | Non-empty usable filename |
| `PERFECT` | Exact boolean `True` or `False` |

### Optional keys

Possible later keys:

- `SEED`
- `ALGORITHM`
- `DISPLAY_MODE`

If they are added, unknown keys must not make the subject configuration fail unless an explicit strict option is requested.

### Internal types

```python
Coordinate = tuple[int, int]

@dataclass(frozen=True)
class Config:
    width: int
    height: int
    entry: Coordinate
    exit: Coordinate
    output_file: str
    perfect: bool
    seed: int | None
```

```python
@dataclass
class Cell:
    walls: int
```

### Wall constants

| Direction | Bit |
|---|---:|
| North | 0 |
| East | 1 |
| South | 2 |
| West | 3 |

Wall operations must always update both neighbouring cells.

### Exit criteria

- Unknown, duplicate, malformed, and missing keys are handled.
- Entry and exit bounds are checked.
- Dimensions must support a meaningful maze or return a clear impossible-parameters error.
- The data model can open, close, encode, and inspect walls.

---

## Phase 3 - Reusable Maze Foundation

### Public class contract

```mermaid
classDiagram
    class MazeGenerator {
        +width: int
        +height: int
        +entry: Coordinate
        +exit: Coordinate
        +perfect: bool
        +seed: int
        +generate() Maze
        +solve() list[str]
        +to_hex_rows() list[str]
        +validate() None
    }

    class Maze {
        +width: int
        +height: int
        +cells: list[list[Cell]]
        +entry: Coordinate
        +exit: Coordinate
        +is_open(x, y, direction) bool
        +open_wall(x, y, direction) void
    }

    class Cell {
        +walls: int
    }

    MazeGenerator --> Maze
    Maze --> Cell
```

### Basic package usage

```python
maze = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit=(19, 14),
    perfect=True,
    seed=42,
)

generated = maze.generate()
solution = maze.solve()
hex_rows = maze.to_hex_rows()
```

### Reproducibility

```mermaid
flowchart LR
    Seed[Optional seed] --> Random[Seeded random.Random]
    Random --> Algorithm[Deterministic generation]
    Algorithm --> MazeA[Reproducible maze]
```

- Use `random.Random(seed)`.
- If no seed is supplied, use a system-generated seed.
- The same seed and dimensions must generate the same maze.
- Store or expose the active seed for debugging and documentation.

### Exit criteria

- `MazeGenerator` can be imported independently.
- Maze state can be inspected.
- No project state or CLI functions are required to use the package.

---

## Phase 4 - Perfect Maze Generation

### Algorithm: recursive backtracker

```mermaid
flowchart TD
    Start[Choose random starting cell] --> Mark[Mark cell visited]
    Mark --> Options[Find unvisited neighbours]
    Options --> Available{Neighbour exists?}
    Available -->|Yes| Pick[Choose random neighbour]
    Pick --> Open[Open shared wall]
    Open --> Recurse[Visit neighbour]
    Recurse --> Options
    Available -->|No| Backtrack[Backtrack]
    Backtrack --> Options
```

### Why this algorithm

- It reliably produces a spanning tree.
- It guarantees full connectivity.
- It creates exactly one route between any two visited cells.
- The implementation is small enough to test and explain.
- Seeding makes it reproducible.

### Perfect-mode invariants

Check all of the following after generation:

- Entry and exit exist.
- Entry and exit are different.
- Every cell is connected.
- The graph has no cycle.
- Every shared wall is represented consistently.
- External border walls are coherent.
- No 3×3 open area exists.
- All entry-to-exit and cell-to-cell routes remain valid.

### Exit criteria

- At least several dimensions pass perfect-generation tests.
- Re-running with the same seed is reproducible.
- The maze is proven perfect without relying only on visual inspection.

---

## Phase 5 - Shortest Path

### Implementation: breadth-first search

```mermaid
flowchart TD
    Entry[Entry coordinate] --> Queue[Create BFS queue]
    Queue --> Visited[Mark entry visited]
    Visited --> Pop[Pop next cell]
    Pop --> Check{This is exit?}
    Check -->|Yes| Rebuild[Rebuild route from parent map]
    Check -->|No| Neighbours[Visit open neighbours]
    Neighbours --> Queue
```

### Path rules

- Follow only open walls.
- Return a sequence containing `N`, `E`, `S`, and `W`.
- Do not assume generation algorithms already know the shortest path.
- Rebuild the path from BFS parent pointers.
- Reject a no-route result as a generation failure.

### Exit criteria

- The path is inside bounds.
- Every step crosses an open wall.
- The path begins at entry and ends at exit.
- A maze on an independent test graph has the known shortest length.

---

## Phase 6 - Non-Perfect Pac-Man Board

### Generation strategy

```mermaid
flowchart TD
    Perfect[Generate perfect maze] --> Corners[Force four corners open]
    Corners --> Centre[Force centre open]
    Centre --> Loops[Open additional internal walls]
    Loops --> Remove[Avoid walls needed for 42]
    Remove --> Limit[Check 3x3 open-area limit]
    Limit --> Validate[Run connectivity and cycle checks]
    Validate --> Valid{At least two independent routes?}
    Valid -->|No| Loops
    Valid -->|Yes| Board[Return Pac-Man board]
```

### Mandatory board properties

- Full graph connectivity.
- Four corners are open corridors.
- Centre is an open corridor.
- At least two independent routes exist.
- Dead ends are rare.
- No 3×3 open area.
- The maze remains usable with pac-gums.

### Independent-route rule

At least two routes must allow alternate movement between relevant parts of the board.

A perfect maze plus exactly one removed wall is not enough:

- It produces a single loop.
- It can remain mostly trap-like.
- It does not meet the intended Pac-Man-style requirement.

### 3×3 open-area guard

Before opening a wall:

1. Temporarily open the wall.
2. Inspect the affected 3×3 neighbourhood.
3. Reject the wall if it creates an open 3×3 block.
4. Prefer a wall whose removal adds a useful alternative route.

### Exit criteria

- The graph is connected.
- The generated graph contains multiple cycles.
- Corner and centre positions are open.
- At most the permitted number of dead ends is present.
- The board is reproducible with a seed.

---

## Phase 7 - “42” Pattern

### Pattern strategy

Place a vertically and horizontally recognizable `"42"` pattern near the centre.

```mermaid
flowchart TD
    Size{Grid large enough?} -->|No| Message[Print clear 42 omission error]
    Size -->|Yes| Mask[Calculate centred 42 cell mask]
    Mask --> Reserve[Reserve closed pattern cells]
    Reserve --> EntryExit[Verify entry and exit remain connected]
    EntryExit --> Doors[Force 42 only through fully closed cells]
    Doors --> Validate[Verify pattern remains visually visible]
```

### Assumed approach

- The pattern is centered.
- Pattern cells are all walls closed.
- Pattern cells are excluded from normal connectivity requirements.
- The entry and exit remain outside the pattern.
- If dimensions prevent the pattern, print an explicit console error and omit it.

### Ambiguity if the pattern blocks valid entry or exit

1. **Preferred:** reject or shift only the pattern placement and keep entry/exit fixed.
2. **Alternative:** reject too-small grids and return an impossible-maze error.
3. **Alternative:** regenerate the pattern placement from a set of supported centered offsets.

The implementation will follow the preferred option unless peer constraints demonstrate that it is insufficient.

### Exit criteria

- Supported grids visibly contain `"42"`.
- Pattern cells have all four walls set.
- Too-small grids emit the required console message.
- Entry and exit remain accessible.

---

## Phase 8 - Output File

### Format

```text
HEXROW
HEXROW
HEXROW

ENTRY_X,ENTRY_Y
EXIT_X,EXIT_Y
SHORTEST_PATH
```

### Encoding

| Wall | Bit |
|---|---:|
| North | `1 << 0` |
| East | `1 << 1` |
| South | `1 << 2` |
| West | `1 << 3` |

### Writer flow

```mermaid
flowchart TD
    Maze[Generated maze] --> Rows[Encode every cell]
    Rows --> Hex[Create hexadecimal row strings]
    Hex --> Metadata[Calculate entry and exit]
    Metadata --> BFS[BFS solution]
    BFS --> Join[Join sections with one empty line]
    Join --> NL[Ensure all lines end with newline]
    NL --> Write[Write OUTPUT_FILE]
```

### Error handling

- Create no partial file for an invalid maze.
- Catch `OSError` and print a clear output-file error.
- Use a context manager to close the file.
- Return a non-zero CLI status on failure.

### Exit criteria

- One hexadecimal digit per cell.
- Row-major output.
- Entry and exit use `x,y`.
- BFS path follows N/E/S/W.
- Every line ends with `\n`.
- The external maze analyzer can read the file.

---

## Phase 9 - MLX Interface

### Selected approach

The visual representation will be an MLX graphical window.

```mermaid
flowchart TD
    Config[Load configuration] --> Generator[Create MazeGenerator]
    Generator --> Generate[Generate maze]
    Generate --> Model[Generated Maze object]
    Model --> MLX[Initialize MLX window]
    MLX --> Render[Draw walls and markers]
    Render --> Events[Handle keyboard and window events]
    Events --> Regenerate{Regenerate?}
    Regenerate -->|Yes| Generate
    Regenerate -->|No| PathToggle{Toggle path?}
    PathToggle -->|Yes| Render
    PathToggle -->|No| Colour{Change wall colour?}
    Colour -->|Yes| Render
    Colour -->|No| Exit{Exit requested?}
    Exit -->|No| Events
    Exit -->|Yes| Close[Close resources]
```

### Required controls

| Interaction | Requirement |
|---|---|
| Regenerate | Generate a new maze with the configured seed behavior |
| Show/hide shortest path | Toggle the path overlay |
| Change wall colour | Update wall drawing without regeneration |
| Exit | Close the MLX window cleanly |

### Optional control

- Display or hide a separate `"42"` colour.
- Add basic keyboard help inside the terminal or window.

### Rendering responsibilities

- Draw walls from the internal maze model.
- Mark entry clearly.
- Mark exit clearly.
- Highlight the shortest path.
- Use no direct dependency on the hexadecimal output format.

### Exit criteria

- The application starts with valid configuration.
- Walls, entry, exit, and solution are visibly distinct.
- Every mandatory interaction works.
- Regeneration does not retain old walls or path state.

---

## Phase 10 - Reusable Package

### Package requirements

- The reusable module is importable with `mazegen`.
- `MazeGenerator` is the public generation API.
- Custom dimensions, entry, exit, perfect mode, and seed can be supplied.
- The package exposes the generated structure.
- The package exposes at least one solution.
- A source package can build a wheel or source archive.

### Build flow

```mermaid
flowchart LR
    Sources[Package sources] --> Build[python -m build]
    Build --> Wheel[mazegen wheel]
    Build --> Sdist[mazegen source archive]
    Wheel --> Venv[Install in clean virtualenv]
    Sdist --> Venv
    Venv --> Import[Test import and generation]
```

### Package-name and documentation rules

- Artifact family name: `mazegen-*`.
- Example: `mazegen-1.0.0-py3-none-any.whl`.
- Include package build metadata in the repository.
- Include API documentation in package README or module documentation.
- Include the same short usage documentation in the main README.

### Exit criteria

- A clean virtual environment can install the package.
- `from mazegen import MazeGenerator` works.
- Basic generation and solution calls work after installation.
- A generated package artifact is inspectable.

---

## Phase 11 - Documentation and Licensing

### README sections

The README must contain:

1. The exact first-line italicized 42 curriculum statement.
2. Description.
3. Instructions.
4. Resources.
5. AI usage description.
6. Configuration format.
7. Chosen maze-generation algorithm and rationale.
8. Reusable package documentation.
9. Team roles.
10. Anticipated planning and final evolution.
11. What worked.
12. What could be improved.
13. Tools used.
14. Bonus features, if implemented.

### LICENSE

Create `LICENSE.md` with a real license that explicitly permits reuse and distribution of the generator.

### Exit criteria

- The README has all mandatory sections.
- The AI disclosure describes the actual tasks used.
- The license is present at the repository root.
- Package usage is documented twice if required by the subject.

---

## Phase 12 - Testing and Quality

### Test dependency and test flow

```mermaid
flowchart TD
    Unit[Unit tests] --> Integration[CLI integration tests]
    Integration --> Generator[Perfect and board invariants]
    Generator --> Analyzer[Subject analyzer or equivalent]
    Analyzer --> Package[Clean virtualenv package test]
    Package --> Lint[flake8 and mypy]
    Lint --> Defects{Defects found?}
    Defects -->|Yes| Fix[Fix root cause]
    Fix --> Unit
    Defects -->|No| Delivery[Delivery candidate]
```

### Required test coverage

| Area | Test cases |
|---|---|
| Config | missing keys, malformed keys, duplicate keys, comments, bounds |
| Coordinates | entry and exit, out-of-bounds positions, identical positions |
| Walls | border walls, shared-wall coherence, encoding |
| Perfect mode | no cycles, full connectivity, one route |
| Board mode | cycles, connectivity, corners, centre, dead ends |
| Open areas | no 3×3 open block |
| 42 | valid grid, too-small grid |
| Solution | direct route, winding route, no route |
| Output | exact structure, newline handling, metadata |
| Reproducibility | two mazes with the same seed |
| CLI | missing argument, invalid file, invalid output |
| Package | clean-env install and import |

### Quality commands

```bash
pytest
flake8 .
mypy . --warn-return-any --warn-unused-ignores \
  --ignore-missing-imports --disallow-untyped-defs \
  --check-untyped-defs
python3 -m build
```

### Exit criteria

- Core tests pass.
- Lint and mypy pass.
- Generated files can be inspected with the supplied analyzer.
- A clean installation works.
- No unhandled exception is reachable from normal invalid input.

---

## Phase 13 - Integration and Peer Readiness

### Readiness checklist

```mermaid
flowchart TD
    A[README complete] --> B[License present]
    B --> C[config.txt present]
    C --> D[CLI works]
    D --> E[Output works]
    E --> F[Perfect mode works]
    F --> G[Board mode works]
    G --> H[42 pattern works or omission is clear]
    H --> I[MLX works]
    I --> J[Package builds]
    J --> K[Peers reviewed core algorithms]
    K --> L[Ready for evaluation]
```

### Peer-review topics

- Why the chosen wall encoding is used.
- How recursive backtracker prevents cycles.
- How BFS reconstructs a shortest path.
- How the non-perfect graph gets independent routes.
- How 3×3 open areas are prevented.
- How shared wall coherence is maintained.
- How the package remains independent from CLI code.

### Defense preparation

Be ready to modify:

- A configuration field.
- A wall helper.
- A display control.
- A generation constraint.
- A solution or output behavior.

The change should be explainable and implementable in minutes.

---

## 14. Bonus Decision Gate

The bonus work should not start until mandatory behavior passes.

```mermaid
flowchart TD
    Start{Choose one bonus path}
    Start -->|Option 1| Braided[Perfectly braided board]
    Start -->|Option 2| Algorithms[Multiple generation algorithms]
    Start -->|Option 3| Animation[Animated generation]

    Braided --> Breadth[Open walls until zero dead ends]
    Algorithms --> Strategy[Strategy interface and seeded dispatch]
    Animation --> Steps[Expose or stream generation steps]
```

### Option 1 - Zero-dead-end board

- **Benefit:** Strong Pac-Man-style result.
- **Cost:** More graph checks and wall-removal work.
- **Risk:** 3×3 open areas and corner constraints can conflict.

### Option 2 - Multiple generation algorithms

- **Benefit:** Demonstrates algorithmic understanding.
- **Cost:** Requires a common generator interface and documentation.
- **Risk:** Extra algorithms can introduce different validation bugs.

### Option 3 - Animated generation

- **Benefit:** Strong visual impression.
- **Cost:** MLX event-loop integration and step recording.
- **Risk:** Animation can slow or complicate regeneration.

**Decision required:** select one bonus path only after the mandatory project is stable.

---
