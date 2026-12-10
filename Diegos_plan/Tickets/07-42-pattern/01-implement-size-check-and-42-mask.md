# Implement the Size Check and 42 Mask

## Goal

Reserve a visible, fully closed `"42"` pattern when the grid is large enough.

```mermaid
flowchart TD
    A{Grid supports 42?}
    A -->|Yes| B[Calculate mask]
    B --> C[Close pattern cells]
    C --> D[Verify entry and exit]
    A -->|No| E[Print clear omission error]
```

## Work

- Design or import a documented 5×? `"42"` pixel mask.
- Center it in supported grids.
- Check dimensions before applying it.
- Set all four walls closed for every pattern cell.
- Exclude pattern cells from normal active connectivity requirements.

## Acceptance Criteria

- Supported grids contain visible closed `"42"` cells.
- Unsupported grids print a clear console message.
- Entry and exit remain outside the pattern or remain reachable.
- Pattern cells do not introduce wall-coherence errors.
