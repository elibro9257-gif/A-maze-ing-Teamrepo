# Validate Configuration Values

## Goal

Prevent impossible dimensions and coordinates from reaching the generator.

## Validation Table

| Field | Rule |
|---|---|
| WIDTH | Positive integer |
| HEIGHT | Positive integer |
| ENTRY | `x,y`, integers, inside bounds |
| EXIT | `x,y`, integers, inside bounds |
| Entry/exit | Must differ |
| PERFECT | Exact `True` or `False` |
| OUTPUT_FILE | Non-empty filename |

## Work

- Parse coordinates from strings such as `0,0`.
- Reject extra commas or non-integer values.
- Reject negative coordinates.
- Reject entry or exit outside the maze.
- Preserve `x` as the horizontal coordinate and `y` as the vertical coordinate.

## Acceptance Criteria

- Every invalid value has a specific error message.
- Valid values are converted to typed fields.
- No indexing happens with out-of-bounds coordinates.

## Test Examples

```text
WIDTH=0
HEIGHT=ten
ENTRY=-1,0
EXIT=20,14
ENTRY=0,0
EXIT=0,0
PERFECT=yes
```
