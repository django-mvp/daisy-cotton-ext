# Heading

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Heading](../../developer/heading.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-heading>`](#c-heading) | The words that open a section or a hero: a short line above, the heading itself, and a sentence under it. |

## `<c-heading>`

The words that open a section or a hero: a short line above, the heading itself, and a sentence under it. Any of the three can be left out.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading: a category, a release name |
| `title` | text |  | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level. It changes what the heading is, never how large it looks. |
| `size` | select: `md`, `lg`, `xl` | `md` | How large the heading is set. md opens a section, lg and xl open a page. |
| `align` | select: `start`, `center`, `end`, `none` | `center` | Which edge the words sit against. none sets nothing, so they follow the text alignment around them. |
| `invert` | boolean | `False` | Light copy, for a dark background |
| `class` | text |  | Extra classes on the wrapper |

