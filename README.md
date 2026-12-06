# white-whale-robotics

A robotics motion planning stack built on
[auto-optimal-control](https://github.com/idm23/auto-optimal-control) (AOC).
Robot models, tasks and planners are written as optimal control problems and
solved with AOC's indirect (Pontryagin) machinery: symbolic derivation,
compiled kernels and shooting from a costate.

> **Status: planning.** The package installs and depends on AOC; nothing is
> implemented yet.

## Installation

```bash
git clone https://github.com/idm23/white-whale-robotics
cd white-whale-robotics
uv sync
uv run pytest
```

CI also runs `uv run ruff check .` and `uv run pyright`. Every function is
annotated (never with `Any`), messages go through `logging` rather than
`print`, and neither tool's suppression comments are used.

AOC compiles its generated kernels when you first build them, so you need a
C compiler (`gcc` or `clang`).

## Developing against a local auto-optimal-control

CI and normal installs use AOC from PyPI, pinned in `uv.lock`. To try changes
to a local AOC checkout (here a sibling directory):

- **One-off:** run anything against the local checkout without touching the
  lockfile.

  ```bash
  uv run --with-editable ../auto-optimal-control pytest
  ```

- **Persistent:** add this to `pyproject.toml`, then `uv sync`:

  ```toml
  [tool.uv.sources]
  auto-optimal-control = { path = "../auto-optimal-control", editable = true }
  ```

  This rewrites `uv.lock` to point at the path, so don't commit either
  change. Release the AOC change to PyPI, bump the requirement here and run
  `uv lock --upgrade-package auto-optimal-control` instead.
