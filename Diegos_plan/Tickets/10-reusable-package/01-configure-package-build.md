# Configure the mazegen Package Build

## Goal

Produce an installable wheel or source archive.

```mermaid
flowchart LR
    Source[mazegen source] --> Build[python -m build]
    Build --> Wheel[wheel]
    Build --> Sdist[source archive]
```

## Work

- Configure package name `mazegen`.
- Set package version.
- Include required metadata and source files.
- Configure a build backend.
- Test local package creation.

## Acceptance Criteria

- A wheel or source archive is generated.
- Filename begins with `mazegen-`.
- Package metadata is valid.
- Building succeeds from a clean checkout.
