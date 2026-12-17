# Django Cookbook

Patterns for Django projects (UI/UX, API, and related topics).

## Prerequisites

- Python 3.15+
- PostgreSQL (see `.env` database settings)
- [uv](https://docs.astral.sh/uv/) for dependencies

## Setup

```bash
uv sync
cp .env.example .env   # when present; configure SECRET_KEY and database
uv run python manage.py migrate
```

## Frontend (Cotton UI + Tailwind)

This project uses a **custom Tailwind build** for [Django Cotton UI](https://django-cotton.com/ui): one compiled stylesheet includes kit utilities and your theme.

| Path | Role |
|------|------|
| `styles/app.css` | Tailwind entry (`@import "tailwindcss"`, kit sources, `@source` globs) |
| `styles/theme.css` | Branding overrides (`:root` / `.dark` CSS variables) |
| `styles/cotton-ui.sources.css` | Generated kit class list (do not edit by hand) |
| `assets/css/tailwind.css` | Build output served in templates via `{% tailwind_css %}` |

After upgrading `django-cotton-ui`, regenerate kit sources and rebuild CSS:

```bash
uv run python manage.py cotton_ui_sources -o styles/cotton-ui.sources.css
uv run python manage.py tailwind build
```

During development, watch and rebuild on change:

```bash
uv run python manage.py tailwind watch
```

Add extra style modules under `styles/` and `@import` them from `styles/app.css`.

Icons (Lucide via [cotton-iconify](https://github.com/nklsw/cotton-iconify)) are documented in [docs/icons.md](docs/icons.md).

## Run

```bash
uv run python manage.py runserver
```

## Tests

```bash
uv run python manage.py test
```