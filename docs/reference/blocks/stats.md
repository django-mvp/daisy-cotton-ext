# Stats

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Stats](../../developer/stats.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-stats.band>`](#c-statsband) | A band of headline figures across the page, under an optional heading. |
| [`<c-stats.change>`](#c-statschange) | The size of a move and which way it went, as a small badge: an arrow, a spoken direction and the amount. |
| [`<c-stats.count>`](#c-statscount) | A figure that counts up from nothing the first time it scrolls into view, and keeps its number after that. |
| [`<c-stats.headline>`](#c-statsheadline) | One figure, set very large and filled with a gradient of the theme's colours, over a line saying what it is. |
| [`<c-stats.progress>`](#c-statsprogress) | A figure with a bar showing how far it has come towards a target or a limit. |
| [`<c-stats.split>`](#c-statssplit) | The case in words on one side and the figures that back it on the other, each figure on a panel of its own. |
| [`<c-stats.trend>`](#c-statstrend) | A figure with how it has moved underneath it: an arrow, the size of the change and what it is measured against. |
| [`<c-stats.trend-centred>`](#c-statstrend-centred) | A trend stat set on the centre line: the icon on top, the figure, what it counts beneath it, then the change. |
| [`<c-stats.trend-corner>`](#c-statstrend-corner) | A trend stat with the change pinned to the top corner, opposite the title, leaving the figure a line to itself. |
| [`<c-stats.trend-footer>`](#c-statstrend-footer) | A trend stat with the change ruled off into a footer along the bottom, apart from the figure it comments on. |
| [`<c-stats.trend-inline>`](#c-statstrend-inline) | A trend stat with the change set beside the figure, on the same line, so the two are read as one statement. |
| [`<c-stats.trend-row>`](#c-statstrend-row) | A trend stat laid on its side: what it counts on the left, the figure and its change on the right. |

## `<c-stats.band>`

A band of headline figures across the page, under an optional heading. For the few numbers a visitor should leave with.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading. Use the title slot instead when it contains markup. Left out, the band is the figures alone. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `cascade` | boolean | `False` | Bring the figures in one after another as the band scrolls into view |
| `invert` | boolean | `False` | Light copy, for a dark background. Each background says whether it wants this. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The figures: any of the stats components, or daisy-cotton's own stat. Three or four read best. |
| `background` | A background block, rendered into a layer behind the figures |

## `<c-stats.change>`

The size of a move and which way it went, as a small badge: an arrow, a spoken direction and the amount. Every trend stat uses it, and it stands alone beside any figure.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `class` | text |  | Extra classes on the badge |

## `<c-stats.count>`

A figure that counts up from nothing the first time it scrolls into view, and keeps its number after that. The finished number is simply there where the browser cannot do it. Put it in a plain grid or a stats band: inside a daisyUI stats row it counts once, as the page loads.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `to` | number | `0` | The whole number it counts up to. It is written without separators, so for a large figure count the leading part and put the rest in suffix: to 12 with a suffix of k. |
| `prefix` | text |  | Written before the number: a currency sign |
| `suffix` | text |  | Written after the number: %, k, +, ms |
| `time` | number | `2` | How long the count takes, in seconds |
| `desc` | text |  | A line under the figure |
| `icon` | text |  | An icon beside the figure, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| `figure` | Beside the figure in place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.headline>`

One figure, set very large and filled with a gradient of the theme's colours, over a line saying what it is. For the single number a page is built round.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `value` | text |  | The figure itself, already formatted. Keep it short: it is set very large. |
| `title` | text |  | What the figure is. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the title |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level of the title |
| `icon` | text |  | An icon above the figure, by the name the project's icon component knows it by. Left out, there is no icon. |
| `speed` | number | `0` | How quickly the colours slide across the figure, as a multiple. 0 holds them still. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `figure` | Above the figure in place of the icon, for anything that is not one: a logo, a picture. |
| `actions` | Under the copy. Write real anchor markup. |

## `<c-stats.progress>`

A figure with a bar showing how far it has come towards a target or a limit. Goes in a daisyUI stats row, beside plain stats or on its own.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts. It also names the bar for a screen reader, and desc does when there is no title. |
| `value` | text |  | The figure itself, already formatted |
| `percent` | number | `0` | How far along, from 0 to 100. Past 100 the bar is simply full. |
| `desc` | text |  | What it is measured against: of a €60k target |
| `variant` | select: `primary`, `secondary`, `accent`, `success`, `warning`, `error` | `primary` | The colour of the filled part. Reach for warning or error when the bar is a limit being approached. |
| `icon` | text |  | An icon beside the figure, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| `figure` | Beside the figure in place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.split>`

The case in words on one side and the figures that back it on the other, each figure on a panel of its own.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The figures: any of the stats components, or daisy-cotton's own stat. Four fill the grid. |
| `actions` | Under the copy. Write real anchor markup. |

## `<c-stats.trend>`

A figure with how it has moved underneath it: an arrow, the size of the change and what it is measured against. The plain stacked layout, for a daisyUI stats row.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| default | Room for a small chart of the run behind the number, from django-mvp-charts or anywhere else. This package draws none of its own. |
| `figure` | In place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.trend-centred>`

A trend stat set on the centre line: the icon on top, the figure, what it counts beneath it, then the change. For a band of figures or a panel that stands alone.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| `figure` | In place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.trend-corner>`

A trend stat with the change pinned to the top corner, opposite the title, leaving the figure a line to itself.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| default | Room for a small chart of the run behind the number, from django-mvp-charts or anywhere else. This package draws none of its own. |

## `<c-stats.trend-footer>`

A trend stat with the change ruled off into a footer along the bottom, apart from the figure it comments on.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| default | Room for a small chart of the run behind the number, from django-mvp-charts or anywhere else. This package draws none of its own. |
| `figure` | In place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.trend-inline>`

A trend stat with the change set beside the figure, on the same line, so the two are read as one statement.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

| Slot | What it holds |
|---|---|
| default | Room for a small chart of the run behind the number, from django-mvp-charts or anywhere else. This package draws none of its own. |
| `figure` | In place of the icon, for anything that is not one: a picture, a logo, an avatar. |

## `<c-stats.trend-row>`

A trend stat laid on its side: what it counts on the left, the figure and its change on the right. For a short list of figures stacked one above another.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text |  | What the figure counts |
| `value` | text |  | The figure itself, already formatted |
| `change` | text |  | The size of the move, already formatted: 12%, 4, €1.2k. Left out, no arrow is drawn. |
| `direction` | select: `up`, `down`, `flat` | `up` | Which way the figure moved |
| `inverse` | boolean | `False` | Set where a fall is the good news: lead time, failures, cost. It swaps which direction is coloured as good. |
| `desc` | text |  | What the change is measured against: since last month |
| `icon` | text |  | An icon, by the name the project's icon component knows it by. Left out, there is no icon. |
| `class` | text |  | Extra classes on the stat |

