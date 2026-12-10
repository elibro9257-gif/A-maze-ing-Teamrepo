# Add Reproducible Seeded Randomness

## Goal

Allow the same seed, dimensions, and options to produce the same maze.

```mermaid
flowchart LR
    Seed[Seed] --> RNG[random.Random]
    RNG --> Choices[Deterministic choices]
    Choices --> Maze[Same maze]
```

## Work

- Use `random.Random(seed)` rather than the module-level generator.
- Accept an optional seed.
- Generate a system seed if one is not supplied.
- Expose or store the active seed.
- Pass the random source to generation helpers.

## Acceptance Criteria

- Two generators with the same seed create identical wall masks.
- Two different seeds normally create different mazes.
- Generation remains deterministic if the algorithm choices are unchanged.
