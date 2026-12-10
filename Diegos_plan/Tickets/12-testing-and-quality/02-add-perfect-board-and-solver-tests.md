# Add Perfect, Board, and Solver Tests

## Goal

Verify graph correctness independently of rendering.

## Work

- Test perfect maze connectivity.
- Test perfect maze cycle count.
- Test no isolated active cells.
- Test non-perfect route count.
- Test corners and centre.
- Test BFS against known routes.
- Test 3×3 open blocks.

## Acceptance Criteria

- Algorithm regressions fail visibly.
- Tests use assertions on graph structure.
- Tests do not rely on ASCII appearance.
