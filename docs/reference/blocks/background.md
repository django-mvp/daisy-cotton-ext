# Backgrounds

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Backgrounds](../../developer/backgrounds.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-background.aurora>`](#c-backgroundaurora) | Three blurred discs of the theme's colours, drifting slowly across each other. |
| [`<c-background.flow>`](#c-backgroundflow) | A wash of three palette colours that slides slowly from side to side. |
| [`<c-background.glow>`](#c-backgroundglow) | Two heavily blurred discs of the theme's own colours. |
| [`<c-background.gradient>`](#c-backgroundgradient) | A wash between two palette colours. |
| [`<c-background.grid>`](#c-backgroundgrid) | A faint ruled grid, drawn in currentColor so it follows the block's text colour. |
| [`<c-background.horizon>`](#c-backgroundhorizon) | A ruled floor running away to a horizon and rolling towards the reader. |
| [`<c-background.hyperspace>`](#c-backgroundhyperspace) | Streaks of light flying out from the centre, as if the page were travelling. |
| [`<c-background.image>`](#c-backgroundimage) | A picture, dimmed by the theme's neutral. |
| [`<c-background.parallax>`](#c-backgroundparallax) | Wraps any background and scrolls it more slowly than the page, so it reads as further away. |
| [`<c-background.particles>`](#c-backgroundparticles) | A scatter of small dots in a palette colour, rising and fading. |

## `<c-background.aurora>`

Three blurred discs of the theme's colours, drifting slowly across each other. No invert needed.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The disc that starts at the top |
| `via` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `accent` | The disc that starts in the middle |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The disc that starts at the foot |
| `intensity` | number | `0.2` | How far the layer comes through, from 0 to 1. Check 0.4 and above against a dark theme. |
| `speed` | number | `1` | How quickly the discs drift, as a multiple: 2 is twice as fast, 0.5 half |
| `class` | text |  | Extra classes on the layer |

## `<c-background.flow>`

A wash of three palette colours that slides slowly from side to side. Needs invert at an opacity of 1.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The first stop |
| `via` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `accent` | The middle stop |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The last stop |
| `opacity` | number | `0.2` | How far the layer comes through, from 0 to 1. 1 needs invert. |
| `speed` | number | `1` | How quickly the wash slides, as a multiple: 2 is twice as fast, 0.5 half |
| `class` | text |  | Extra classes on the layer |

## `<c-background.glow>`

Two heavily blurred discs of the theme's own colours. No invert needed.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The disc at the top |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The disc at the foot |
| `intensity` | number | `0.2` | How far the discs come through, from 0 to 1. Check 0.3 and above against a dark theme. |
| `class` | text |  | Extra classes on the layer |

## `<c-background.gradient>`

A wash between two palette colours. Needs invert at an opacity of 1.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The first stop |
| `via` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` |  | An optional middle stop |
| `to` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `secondary` | The last stop |
| `direction` | select: `t`, `tr`, `r`, `br`, `b`, `bl`, `l`, `tl` | `br` | Which way the wash runs |
| `opacity` | number | `0.2` | How much of the wash shows over the block's own surface, from 0 to 1. 1 needs invert. |
| `class` | text |  | Extra classes on the layer |

## `<c-background.grid>`

A faint ruled grid, drawn in currentColor so it follows the block's text colour.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `size` | number | `3.5` | How far apart the rules sit, in rem |
| `intensity` | number | `0.1` | How far the rules come through, from 0 to 1 |
| `flat` | boolean | `False` | Rule the whole area evenly instead of fading out towards the foot |
| `class` | text |  | Extra classes on the layer |

## `<c-background.horizon>`

A ruled floor running away to a horizon and rolling towards the reader. Drawn in currentColor.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `size` | number | `3.5` | The side of one square, in rem. Below 2.5 the floor shimmers towards the horizon, most of all at speed. |
| `intensity` | number | `0.2` | How far the layer comes through, from 0 to 1. |
| `speed` | number | `1` | How quickly the floor rolls, as a multiple: 2 is twice as fast, 0.5 half |
| `class` | text |  | Extra classes on the layer |

## `<c-background.hyperspace>`

Streaks of light flying out from the centre, as if the page were travelling. Best on a dark surface, with invert.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `base-100` | The colour of the streaks |
| `density` | number | `1` | How many streaks, as a multiple of the usual forty: 2 is eighty, 0.5 twenty. Stops at three hundred. |
| `intensity` | number | `0.6` | How far the streaks come through, from 0 to 1 |
| `speed` | number | `1` | How quickly the streaks fly, as a multiple: 2 is twice as fast, 0.5 half |
| `class` | text |  | Extra classes on the layer |

## `<c-background.image>`

A picture, dimmed by the theme's neutral. Always pair it with invert on the block.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `src` | text |  | URL of the image. Without one the layer renders only the dim. |
| `dim` | number | `0.7` | How far the picture is dimmed, from 0 to 1. This is what makes the copy readable. |
| `position` | select: `center`, `top`, `bottom`, `left`, `right` | `center` | Where the picture sits inside its frame |
| `class` | text |  | Extra classes on the layer |

## `<c-background.parallax>`

Wraps any background and scrolls it more slowly than the page, so it reads as further away. Stays still where the browser cannot do it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `speed` | number | `0.8` | How fast the layer scrolls against the page. 1 moves with the page, 0.5 at half its speed, 0 not at all. |
| `class` | text |  | Extra classes on the layer |

| Slot | What it holds |
|---|---|
| default | What moves. Two of these at different speeds read as two distances. |

## `<c-background.particles>`

A scatter of small dots in a palette colour, rising and fading. No invert needed.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-100`, `base-200`, `base-300` | `primary` | The colour of the dots |
| `intensity` | number | `0.4` | How far the layer comes through, from 0 to 1. |
| `speed` | number | `1` | How quickly the dots rise, as a multiple: 2 is twice as fast, 0.5 half |
| `class` | text |  | Extra classes on the layer |

