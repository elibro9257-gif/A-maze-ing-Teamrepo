# Create Makefile and Development Tools

## Goal

Provide one-command setup, execution, debugging, cleanup, and quality checks.

## Dependencies

- Ticket `01-create-python-project-layout.md`

```mermaid
flowchart LR
    Install[make install] --> Run[make run]
    Run --> Debug[make debug]
    Run --> Lint[make lint]
    Lint --> Clean[make clean]
```

## Work

Create a `Makefile` containing:

- `install`
- `run`
- `debug`
- `clean`
- `lint`
- `lint-strict`

The lint target must execute the exact mandatory `flake8` and `mypy` commands specified by the subject.

The debug target may run the entry point through `pdb`.

## Acceptance Criteria

- Every named target exists.
- `make run` executes `python3 a_maze_ing.py config.txt`.
- `make clean` removes Python caches and build caches.
- `make lint` uses the mandatory flags.
- `lint-strict` uses `mypy . --strict` when dependencies are available.

## Suggested Test

```bash
make clean
make lint
```
