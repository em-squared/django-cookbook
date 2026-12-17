# Icons

This project renders icons as [Django Cotton](https://django-cotton.com/) components generated from [Iconify](https://iconify.design/) data using [cotton-iconify](https://github.com/nklsw/cotton-iconify).

Generated components live under `templates/components/icons/`. With `COTTON_DIR = "components"` in settings, each file becomes an `icons.*` c-tag (for example `menu.html` → `<c-icons.menu />`).

## Dependency

`cotton-iconify` is a **development** dependency (code generator only). It is not required at runtime in production.

```bash
uv sync --group dev
```

## Generating icons

The CLI downloads Iconify JSON for an icon set and writes one Cotton component per icon.

### Lucide icons (this repo)

Project convention:

```bash
uv run cotton-iconify -o templates/components/icons lucide
```

That form is enough for a single icon when you pass `lucide:icon-name` (see below). To generate **every** Lucide icon into `templates/components/icons/`, add `--all`:

```bash
uv run cotton-iconify --all -o templates/components/icons lucide
```

Overwrite existing files without prompts with `--force`:

```bash
uv run cotton-iconify --all --force -o templates/components/icons lucide
```

### Single icon

Pass a full Iconify reference (`set:icon-name`):

```bash
uv run cotton-iconify -o templates/components/icons lucide:panel-left-close
```

That creates `panel_left_close.html` (snake_case filenames are the default).

### CLI reference

| Option | Purpose |
|--------|---------|
| `-o`, `--output` | Output directory (here: `templates/components/icons`) |
| `-a`, `--all` | Generate every icon in the set |
| `-f`, `--force` | Overwrite without asking |
| `-k`, `--kebab` | Kebab-case filenames instead of snake_case |
| `-p`, `--file-prefix` | Prefix for generated filenames |

Run `uv run cotton-iconify --help` for the full list.

Browse names on [Iconify](https://icon-sets.iconify.design/lucide/) (Lucide collection). Iconify uses kebab-case; cotton-iconify maps them to **snake_case** component names unless you pass `--kebab`.

### Variants

Lucide icons with style suffixes in Iconify (for example `filled`, `duotone`) become separate components:

- `book-text-filled` → `<c-icons.book-text-filled />`
- `panel-left-close-duotone` → `<c-icons.panel-left-close-duotone />`

## Using icons in templates

Use c-tags. Pass HTML attributes (especially `class`) on the component; they are merged onto the root `<svg>` via `{{ attrs }}`.

```django
<c-icons.menu class="size-6" />
<c-icons.book-text-filled class="size-8 text-accent" />
<c-icons.panel-left-close-duotone class="size-6 shrink-0" />
```

**Sizing:** Prefer Tailwind utilities such as `size-5`, `size-6`, or `w-4 h-4`. SVGs use `currentColor`, so text color utilities (`text-ink-500`, `text-accent`, etc.) control the glyph color.

**Explicit dimensions:** Components declare `width`, `height`, and `viewBox` on `<c-vars />`. Override when needed:

```django
<c-icons.menu width="20" height="20" class="text-ink-600" />
```

### Examples in this project

- `templates/components/header/index.html` — menu, sidebar toggles, ellipsis
- `templates/components/sidebar/header.html` — branding icon

### Cotton UI slots

Kit components that accept icon slots (for example `<c-ui.mode-toggle>`) can use the same c-tags in named slots instead of inline SVG.

## Maintenance

- **Do not hand-edit** files under `templates/components/icons/`; regenerate with cotton-iconify so updates stay consistent.
- After adding new icons, run `uv run python manage.py tailwind build` if you introduced new utility classes in templates (standard Tailwind workflow).
- To switch icon sets or add another collection, use a separate output folder or naming convention and generate with the appropriate Iconify prefix (not only `lucide`).

## Related

- [Django Cotton components](https://django-cotton.com/docs/components)
- [Frontend / Tailwind setup](../README.md#frontend-cotton-ui--tailwind)