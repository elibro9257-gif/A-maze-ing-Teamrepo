# Force the Four Corners and Centre Open

## Goal

Make Pac-Man board positions usable.

```mermaid
flowchart TD
    TL[Top-left corner]
    TR[Top-right corner]
    BL[Bottom-left corner]
    BR[Bottom-right corner]
    C[Centre]
```

## Work

- Open at least one or more walls for each corner.
- Open the center corridor for odd or even dimensions.
- Define a centre strategy for even-sized grids.
- Keep corner and centre moves legal through wall updates.
- Protect these positions from later closure.

## Acceptance Criteria

- All four corners are open passages.
- The centre position is reachable and open.
- Entry or exit does not interfere if it is at a required position.
- Output encodes all openings consistently.
