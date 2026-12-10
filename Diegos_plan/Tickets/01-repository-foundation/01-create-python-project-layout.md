# Create the Python Project Layout

## Goal

Create the initial runnable repository structure and core configuration files.

```mermaid
flowchart TD
    A[Create directories] --> B[Create entry point]
    B --> C[Add package metadata]
    C --> D[Add git ignore]
    D --> E[Verify Python import]
```

## Work

- Create `a_maze_ing.py`.
- Create the `mazegen/` package directory.
- Create `tests/`.
- Add a default `config.txt`.
- Add `.gitignore` for Python, virtual environments, build products, and caches.
- Add `pyproject.toml` with Python 3.10+ and package metadata.

Start with a minimal entry point that reports that configuration loading is not implemented yet.

## Acceptance Criteria

- `python3 a_maze_ing.py` runs without crashing.
- `import mazegen` can find the package.
- Generated cache folders are excluded by Git.
- Repository structure matches the engineering plan.

## Suggested Test

```bash
python3 a_maze_ing.py
python3 -c "import mazegen"
git status --short
```
