# Contributing

## Setup

```bash
uv sync
npm install
uv run pre-commit install
uv run playwright install chromium
```

`npm install` is only for building the stylesheet. Nothing under `node_modules` is needed at runtime. Chromium is for the tests that load the stylesheet beside a host's and read computed styles back. Without it those tests skip, and say so.

## Checks

```bash
uv run pytest
uv run pre-commit run --all-files
npm test
```

`npm test` fails when the committed stylesheet no longer matches its source. The example project runs with `uv run python manage.py runserver`.

## Building the stylesheet

The built CSS is committed, so installing the package needs no Node toolchain. After changing what it emits:

```bash
npm run build:css     # or watch:css
```

Every utility in a template is written with the `dce:` prefix, `dce:flex` and `dce:md:py-16`, and daisyUI classes are written without it. The prefix keeps this stylesheet from overriding a host's own utilities ([ADR 0012](docs/adr/0012-package-utilities-carry-a-prefix.md)).

`assets/daisy-cotton-ext.css` is the entry. It scans this package's own templates, so a utility a new block uses is picked up by rebuilding. The `@source inline(...)` entries cover what scanning cannot see: classes composed at render time, and the utilities the next blocks are being designed against. `tests/test_stylesheet.py` measures the result.

## Rules

Every change is held to [`CONSTITUTION.md`](CONSTITUTION.md) and the three pages it points at:

- [Testing standards](docs/contributing/standards/testing.md): what gets a test, the test-first cycle, test structure and the coverage floors.
- [Code documentation standards](docs/contributing/standards/code-documentation.md): docstrings, component annotations and comments.
- [Django standards](docs/contributing/standards/django.md): where code lives, models, queries, forms, views, templates and when a new abstraction is worth adding.

## Recording a change

Record each change as a file in `changelog.d/` instead of editing `CHANGELOG.md`. Run `scriv create` (it needs the `[tool.scriv]` settings from `templates/scriv.toml` in the shared CI repository, django-mvp/shared, pasted into `pyproject.toml`), or add the file by hand: a Markdown file with a `### Added`, `### Changed`, `### Deprecated`, `### Removed`, `### Fixed` or `### Security` heading and one bullet for the change. The release collects the files into `CHANGELOG.md`.
