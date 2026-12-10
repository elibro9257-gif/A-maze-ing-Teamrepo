# Write Entry, Exit, and Solution Metadata

## Goal

Complete the output file with coordinates and shortest-path text.

## Work

- Write maze rows.
- Write one empty line.
- Write entry as `x,y`.
- Write exit as `x,y`.
- Write shortest-path letters from the BFS result.
- Ensure every line ends with `\n`.

## Output Shape

```text
row
row

entry_x,entry_y
exit_x,exit_y
NESW
```

## Acceptance Criteria

- Metadata follows the exact subject order.
- BFS output is used instead of a hand-written route.
- There are no trailing values after the solution.
- I/O uses a context manager.
