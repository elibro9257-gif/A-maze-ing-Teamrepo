# Implement the KEY=VALUE Configuration Parser

## Goal

Read the only CLI argument and convert it into a validated configuration object.

```mermaid
flowchart TD
    A[Read argument] --> B[Open file]
    B --> C[Ignore comments and blanks]
    C --> D[Split at first equals sign]
    D --> E[Store key-value pairs]
    E --> F[Validate required keys]
```

## Mandatory Keys

- `WIDTH`
- `HEIGHT`
- `ENTRY`
- `EXIT`
- `OUTPUT_FILE`
- `PERFECT`

## Work

- Require exactly one configuration argument.
- Ignore lines starting with `#`.
- Accept surrounding whitespace.
- Detect duplicate keys.
- Detect unknown keys or allow explicitly documented optional keys.
- Use a context manager to open the file.
- Raise `ConfigError` for malformed input.

## Acceptance Criteria

- Valid config produces a `Config` object.
- Missing keys produce a clear error.
- Malformed lines produce a clear error.
- Missing files produce a clear error.
- Comments and blank lines are ignored.
