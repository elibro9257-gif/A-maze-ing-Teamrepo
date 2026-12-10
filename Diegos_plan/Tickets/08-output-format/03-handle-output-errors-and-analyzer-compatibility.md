# Handle Output Errors and Analyzer Compatibility

## Goal

Make the output file reliable for manual and automated validation.

## Work

- Create an output writer test.
- Catch `OSError`.
- Avoid corrupting an existing file if encoding or validation fails.
- Test compatibility with the subject's maze analyzer if available.
- Print a clear error and return non-zero status on failure.

## Acceptance Criteria

- Invalid maze state does not overwrite the output file.
- Writable files are closed normally.
- Unwritable paths produce a clear CLI message.
- Analyzer checks pass for perfect and non-perfect modes.
