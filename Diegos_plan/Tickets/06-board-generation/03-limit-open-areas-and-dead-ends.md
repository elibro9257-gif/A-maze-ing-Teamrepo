# Limit 3×3 Open Areas and Dead Ends

## Goal

Produce a playable board rather than a random loose wall configuration.

## Work

- Before opening a wall, test affected 3×3 blocks.
- Reject an opening that produces an entirely open 3×3 block.
- Count dead ends.
- Prefer low-dead-end openings.
- Keep at least two independent routes.
- Do not accidentally create isolated cells.

## Acceptance Criteria

- No 3×3 open block exists.
- Dead-end count is measured and remains low.
- The board stays fully connected.
- Board validation is independent of visual inspection.
