# Add Path Toggle and Wall-Colour Controls

## Goal

Provide the mandatory show/hide path and wall-colour interactions.

## Work

- Bind a key to show or hide the shortest path.
- Calculate the path only once per maze if practical.
- Bind a key or keys to cycle wall colours.
- Re-render without changing wall state.
- Optionally add a distinct `"42"` colour.

## Acceptance Criteria

- Path visibility toggles visibly.
- The displayed path uses only open wall steps.
- Wall colour changes appear immediately.
- Regeneration resets or preserves controls according to documented behavior.
