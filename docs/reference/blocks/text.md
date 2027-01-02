# Text effects

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Text effects](../../developer/text-effects.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-text.depth>`](#c-textdepth) | Gives the words it wraps a solid edge in one of the theme's colours, stepping down and to the right, so they stand off the page. |
| [`<c-text.glitch>`](#c-textglitch) | Breaks the words it wraps into slices that jump sideways in two of the theme's colours for a moment, every few seconds. |
| [`<c-text.glow>`](#c-textglow) | Lights the words it wraps in one of the theme's colours, with a soft halo of the same colour behind them. |
| [`<c-text.gradient>`](#c-textgradient) | Fills the words it wraps with a gradient of three of the theme's colours, sliding slowly from one end to the other. |
| [`<c-text.marker>`](#c-textmarker) | Draws a stroke of one of the theme's colours under the words it wraps, from left to right, once, as the page loads. |
| [`<c-text.outline>`](#c-textoutline) | Draws the words it wraps as an outline in one of the theme's colours, with nothing inside the letters. |
| [`<c-text.shimmer>`](#c-textshimmer) | Sweeps a band of one of the theme's colours across the words it wraps, like light catching them. |
| [`<c-text.typewriter>`](#c-texttypewriter) | Types a line out a letter at a time, once, with a caret that follows the last letter and blinks three times when it is done. |
| [`<c-text.wave>`](#c-textwave) | Sends a ripple along a line, each letter rising and settling a moment after the one before it. |

## `<c-text.depth>`

Gives the words it wraps a solid edge in one of the theme's colours, stepping down and to the right, so they stand off the page. Headings only.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the edge |
| `depth` | number | `1` | How far the words stand off, as a multiple: 2 is twice as deep, and 0 lies flat |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to raise |

## `<c-text.glitch>`

Breaks the words it wraps into slices that jump sideways in two of the theme's colours for a moment, every few seconds. A few words, on one line.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the slices that jump left |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The colour of the slices that jump right |
| `intensity` | number | `1` | How far the slices jump, as a multiple: 2 is twice as far |
| `frequency` | number | `1` | How often it breaks, as a multiple: 1 is every four seconds, 2 every two, and 0 never |
| `repeat` | number |  | How many times it breaks before it stops. Left out, it never stops. |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to break. Rendered three times, so plain words and nothing with an id. |

## `<c-text.glow>`

Lights the words it wraps in one of the theme's colours, with a soft halo of the same colour behind them. A few words, on one line.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the words and their halo |
| `intensity` | number | `0.7` | How strong the halo is, from 0 to 1 |
| `spread` | number | `1` | How far the halo reaches, as a multiple: 2 is twice as far |
| `pulse` | number | `0` | How quickly the halo breathes, as a multiple: 1 is once every three seconds, and 0 holds it steady |
| `repeat` | number |  | How many times the halo breathes before it stops. Left out, it never stops. |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to light. Rendered twice, so plain words and nothing with an id. |

## `<c-text.gradient>`

Fills the words it wraps with a gradient of three of the theme's colours, sliding slowly from one end to the other. Headings only.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour the gradient starts on |
| `via` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `accent` | The colour in the middle |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The colour the gradient ends on |
| `speed` | number | `1` | How quickly the colours slide, as a multiple: 2 is twice as fast, 0.5 half, and 0 holds them still |
| `repeat` | number |  | How many times it slides before it stops. Left out, it never stops. |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to fill |

## `<c-text.marker>`

Draws a stroke of one of the theme's colours under the words it wraps, from left to right, once, as the page loads.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the stroke |
| `size` | number | `0.25` | How thick the stroke is, as a share of the height of the letters. Keep it under 0.4, or it runs behind the words. |
| `speed` | number | `1` | How quickly it is drawn, as a multiple: 2 is twice as fast, 0.5 half, and 0 leaves it drawn from the start |
| `delay` | number | `0.3` | How many seconds pass before it starts |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to underline |

## `<c-text.outline>`

Draws the words it wraps as an outline in one of the theme's colours, with nothing inside the letters. Headings only.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-content` | `base-content` | The colour of the line |
| `weight` | number | `1.5` | How thick the line is, in pixels |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words to outline |

## `<c-text.shimmer>`

Sweeps a band of one of the theme's colours across the words it wraps, like light catching them. The words keep their own colour.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the band |
| `speed` | number | `1` | How fast the band travels across the words, as a multiple: 2 is twice as fast, 0.5 half. It never takes longer to cross than the wait between crossings. |
| `frequency` | number | `1` | How often the band crosses, as a multiple: 1 is once every three and a half seconds, 2 twice as often, and 0 never |
| `repeat` | number |  | How many times the band crosses before it stops. Left out, it never stops. |
| `class` | text |  | Extra classes on the span |

| Slot | What it holds |
|---|---|
| default | The words the band crosses |

## `<c-text.typewriter>`

Types a line out a letter at a time, once, with a caret that follows the last letter and blinks three times when it is done.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `text` | text |  | Required. The line to type. Plain words: it is split into its letters. |
| `speed` | number | `1` | How quickly it types, as a multiple: 2 is twice as fast, 0.5 half, and 0 leaves the line typed from the start |
| `delay` | number | `0.3` | How many seconds pass before the first letter |
| `class` | text |  | Extra classes on the span |

## `<c-text.wave>`

Sends a ripple along a line, each letter rising and settling a moment after the one before it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `text` | text |  | Required. The line to set moving. Plain words: it is split into its letters. |
| `height` | number | `0.2` | How far a letter rises, as a share of its own height |
| `speed` | number | `1` | How quickly the ripple travels, as a multiple: 2 is twice as fast, 0.5 half, and 0 holds the line still |
| `repeat` | number |  | How many times each letter rises before it stops. Left out, it never stops. |
| `class` | text |  | Extra classes on the span |

