# A-Maze-Ing Work Tickets

Select tickets in folder order. Each numbered folder belongs to a development phase from [the engineering plan](../Diegos_plan/development_plan.md).

```mermaid
flowchart LR
    A[Foundation] --> B[Config and types]
    B --> C[Maze foundation]
    C --> D[Perfect generator]
    D --> E[Shortest path]
    E --> F[Pac-Man board]
    F --> G[42 pattern]
    G --> H[Hex output]
    H --> I[MLX interface]
    I --> J[Package]
    J --> K[Docs and license]
    K --> L[Tests]
    L --> M[Integration]
    M --> N[Optional bonuses]
```

Before starting a ticket:

- Read the ticket's dependencies.
- Read the relevant section of the engineering plan.
- Create or update focused tests before finishing.
- Link the ticket to the pull request or commit.
- Ask for peer review of algorithmic work.
