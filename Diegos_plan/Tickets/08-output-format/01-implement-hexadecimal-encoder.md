# Implement Hexadecimal Cell Encoding

## Goal

Convert wall bits into one character per maze cell.

```mermaid
flowchart LR
    N[North 1] --> Hex[Mask]
    E[East 2] --> Hex
    S[South 4] --> Hex
    W[West 8] --> Hex
    Hex --> Char[0-F]
```

## Work

- Encode North in bit 0.
- Encode East in bit 1.
- Encode South in bit 2.
- Encode West in bit 3.
- Emit one row per maze row.
- Use uppercase or lowercase consistently.

## Examples

```text
North only: 1
North + West: 9
East + West: 10
All walls: 15
```

## Acceptance Criteria

- Every cell encodes a value from `0` to `F`.
- Shared walls encode consistently.
- Output row count equals height.
- Output row length equals width.
