# Marquee

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Marquee](../../developer/logos-and-the-marquee.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-marquee>`](#c-marquee) | A row of anything, moving across the page without end, like a conveyor belt. |
| [`<c-marquee.pause>`](#c-marqueepause) | The control that stops and restarts a marquee. |

## `<c-marquee>`

A row of anything, moving across the page without end, like a conveyor belt. It stops under the pointer, while anything in it has focus, and when its pause control is pressed.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `speed` | number | `1` | How quickly the row travels, as a multiple: 2 is twice as fast, 0.5 half. At 1 the row passes once in forty seconds, however much it holds. |
| `reverse` | boolean | `False` | Travel from left to right |
| `gap` | select: `sm`, `md`, `lg` | `md` | The room between one item and the next |
| `fade` | boolean | `True` | Fade the row out at both ends, so items arrive and leave instead of being cut off |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Say what is moving: Pause the sponsors' logos. Left empty, it is a translated Pause the movement. |
| `class` | text |  | Extra classes on the outer element |

| Slot | What it holds |
|---|---|
| default | The items. Anything at all: logos, cards, badges. Written once, in the order they pass. |

## `<c-marquee.pause>`

The control that stops and restarts a marquee. A marquee draws its own. A block with several rows draws one of these for all of them.

| Attribute | Type | What it does |
|---|---|---|
| `label` | text | The control's name, for a screen reader. Say what is moving. Left empty, it is a translated Pause the movement. |
| `class` | text | Extra classes on the control |

