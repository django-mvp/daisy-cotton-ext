# Reveals

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Reveals](../../developer/reveals.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-reveal.cascade>`](#c-revealcascade) | Wraps a row or a grid and brings its children in one after another as they scroll into view. |
| [`<c-reveal.enter>`](#c-revealenter) | Wraps anything and brings it in as it scrolls into view: fading, rising, sliding, growing or coming into focus. |
| [`<c-reveal.hover>`](#c-revealhover) | A picture or a card with a caption kept out of sight until it is pointed at or focused. |
| [`<c-reveal.stack>`](#c-revealstack) | Wraps a run of panels so each one stops at the top of the screen and the next slides up over it. |
| [`<c-reveal.wipe>`](#c-revealwipe) | Wraps a picture and uncovers it from one edge as it scrolls into view, while it settles from a slight zoom. |
| [`<c-reveal.words>`](#c-revealwords) | A paragraph that starts dim and lights up a word at a time as it is scrolled through. |

## `<c-reveal.cascade>`

Wraps a row or a grid and brings its children in one after another as they scroll into view. Simply there where the browser cannot do it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `effect` | select: `up`, `down`, `left`, `right`, `zoom`, `blur`, `fade` | `up` | How each child arrives. A direction is the way it travels, so up rises into place from below. |
| `distance` | number | `2` | How far each child travels, in rem. Used by up, down, left and right. |
| `step` | number | `0.25` | How far each child waits behind the one before it, as a share of its own height |
| `per` | number | `0` | How many children sit in a row, so the count starts again on each row. 0 counts straight through. |
| `over` | number | `1` | How much scrolling each arrival takes, as a multiple of the child's own height |
| `class` | text |  | Extra classes on the wrapper. The grid or flex layout goes here: grid gap-6 md:grid-cols-3. |

| Slot | What it holds |
|---|---|
| default | Each direct child arrives by itself. The first twelve are staggered and any after that arrive with the first. |

## `<c-reveal.enter>`

Wraps anything and brings it in as it scrolls into view: fading, rising, sliding, growing or coming into focus. Simply there where the browser cannot do it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `effect` | select: `up`, `down`, `left`, `right`, `zoom`, `blur`, `fade` | `up` | How it arrives. A direction is the way it travels, so up rises into place from below. |
| `distance` | number | `2` | How far it travels, in rem. Used by up, down, left and right. |
| `over` | number | `1` | How much scrolling the arrival takes, as a multiple of the element's own height: 1 finishes as its bottom edge comes into view, 2 takes twice as long. |
| `class` | text |  | Extra classes on the wrapper |

| Slot | What it holds |
|---|---|
| default | Anything: a heading, a card, a picture, a whole row. |

## `<c-reveal.hover>`

A picture or a card with a caption kept out of sight until it is pointed at or focused. On a touch screen the caption is always there.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `effect` | select: `slide`, `cover` | `slide` | How the caption arrives. slide brings a strip up from the bottom edge, cover fades a panel in over the whole thing. |
| `zoom` | number | `1.05` | How far the picture grows while the caption shows, as a multiple of its size. 1 holds it still. |
| `label` | text |  | A name for the whole thing, read out when it takes focus |
| `class` | text |  | Extra classes on the frame. Rounded corners and the aspect ratio go here. |

| Slot | What it holds |
|---|---|
| default | A picture, usually. |
| `caption` | What is revealed. A title and a line, a link, a button. |

## `<c-reveal.stack>`

Wraps a run of panels so each one stops at the top of the screen and the next slides up over it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `top` | number | `0` | How far below the top of the screen a panel stops, in rem. The height of a fixed navbar, usually. |
| `step` | number | `0` | How much lower each panel stops than the one before, in rem, so the edges of the covered ones stay showing like a deck of cards |
| `class` | text |  | Extra classes on the wrapper. A gap between panels goes here: space-y-6. |

| Slot | What it holds |
|---|---|
| default | Each direct child is one panel. Give each a solid surface, or the one underneath shows through. |

## `<c-reveal.wipe>`

Wraps a picture and uncovers it from one edge as it scrolls into view, while it settles from a slight zoom. Simply there where the browser cannot do it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `from` | select: `left`, `right`, `top`, `bottom`, `centre` | `left` | The edge the picture is uncovered from. centre opens outwards to both sides. |
| `zoom` | number | `1.1` | How enlarged the picture starts, as a multiple of its size. 1 holds it still. |
| `over` | number | `1` | How much scrolling the wipe takes, as a multiple of the picture's own height |
| `class` | text |  | Extra classes on the frame. Rounded corners go here. |

| Slot | What it holds |
|---|---|
| default | An img, a mockup, a card. Anything with a box. |

## `<c-reveal.words>`

A paragraph that starts dim and lights up a word at a time as it is scrolled through. Reads at full strength where the browser cannot do it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `text` | text |  | Required. The paragraph. Plain words: it is split on its spaces. |
| `dim` | number | `0.25` | How faint a word is before it is reached, from 0 to 1 |
| `start` | number | `0.1` | How far up the screen the paragraph has come when the first word lights, from 0 at the bottom edge to 1 once it has left the top |
| `end` | number | `0.5` | How far up the screen it has come when the last word lights. 0.5 is the middle. |
| `class` | text |  | Extra classes on the paragraph. Its size and weight go here. |

