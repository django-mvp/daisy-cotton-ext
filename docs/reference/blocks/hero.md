# Heroes

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Heroes](../../developer/heroes.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-hero.centred>`](#c-herocentred) | One column, centred. |
| [`<c-hero.highlight>`](#c-herohighlight) | Fills the words it wraps with one of the theme's colour pairs. |
| [`<c-hero.showcase>`](#c-heroshowcase) | Centred copy over a wide, lifted product panel. |
| [`<c-hero.split>`](#c-herosplit) | Copy beside a visual, stacking to one column below the lg breakpoint. |

## `<c-hero.centred>`

One column, centred. The default opener, for when the words are the product.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading — a category, a release name |
| `title` | text | `Ship the page, not the CSS` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right for a landing page. |
| `invert` | boolean | `False` | Light copy, for a dark background. Each background says whether it wants this. |
| `size` | select: `sm`, `md`, `lg`, `screen` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the copy |
| `announcement` | Above the eyebrow. A pill linking to the latest release, usually. |
| `actions` | The button row. Write real anchor markup, so it can post, submit or carry anything. |
| `footnote` | Under the actions. A trust line, a rating, a row of logos. |

## `<c-hero.highlight>`

Fills the words it wraps with one of the theme's colour pairs. Headings only.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent` | `primary` | Which colour pair fills the swash |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to mark |

## `<c-hero.showcase>`

Centred copy over a wide, lifted product panel.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text | `Your whole estate, on one screen` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right for a landing page. |
| `invert` | boolean | `False` | Light copy, for a dark background |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the copy |
| `announcement` | Above the eyebrow |
| `actions` | The button row. Write real anchor markup, so it can post, submit or carry anything. |
| `footnote` | Under the actions, above the visual |
| `media` | The visual. This block frames and lifts it, so pass the bare thing. |

## `<c-hero.split>`

Copy beside a visual, stacking to one column below the lg breakpoint.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text | `Every release, and who shipped it` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right for a landing page. |
| `reverse` | boolean | `False` | Swap the columns at wide widths. No effect once the block has stacked. |
| `invert` | boolean | `False` | Light copy, for a dark background |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the copy |
| `announcement` | Above the eyebrow |
| `actions` | The button row. Write real anchor markup, so it can post, submit or carry anything. |
| `footnote` | Under the actions |
| `media` | The visual. An image, a mockup, a card, an SVG, a form. |

