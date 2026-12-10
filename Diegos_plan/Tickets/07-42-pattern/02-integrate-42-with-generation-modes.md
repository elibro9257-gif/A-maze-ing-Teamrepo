# Integrate 42 with Both Generation Modes

## Goal

Ensure the pattern works in perfect and non-perfect mazes without corrupting validity.

## Work

- Reserve pattern cells before generation or close them afterward.
- Prevent the pattern from changing the entry or exit.
- In perfect mode, account for special cells separately.
- In board mode, do not rely on pattern cells for required routes.
- Re-run connectivity and shortest-path checks after masking.

## Acceptance Criteria

- Pattern application does not create illegal wall asymmetry.
- The entry-to-exit path avoids closed cells unless that route is impossible.
- Invalid entry/exit locations produce a clear configuration error.
- Pattern omission is tested on small grids.
