# Quotes

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Quotes](../../developer/quotes.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-quote.bubble>`](#c-quotebubble) | A quotation in a speech bubble, with its tail pointing at the person who said it. |
| [`<c-quote.byline>`](#c-quotebyline) | Who said it: a small portrait, the name, and what they do or where it was published. |
| [`<c-quote.card>`](#c-quotecard) | A quotation in a card, with the person at the foot and an optional row of stars. |
| [`<c-quote.centred>`](#c-quotecentred) | One quotation, large and centred, across the full width of the page. |
| [`<c-quote.mark>`](#c-quotemark) | A quotation under one oversized quotation mark in a colour of the theme. |
| [`<c-quote.pull>`](#c-quotepull) | A quotation set off from the text around it by a rule down its leading edge. |
| [`<c-quote.split>`](#c-quotesplit) | A picture of the person beside what they said, stacking to one column below the lg breakpoint. |
| [`<c-quote.wall>`](#c-quotewall) | Many quotations at once, packed into columns so that long and short ones sit together without gaps. |

## `<c-quote.bubble>`

A quotation in a speech bubble, with its tail pointing at the person who said it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | A portrait of the person |
| `variant` | select: `base-100`, `base-200`, `base-300`, `primary`, `secondary`, `accent`, `neutral` | `base-200` | The colour of the bubble. The words take the colour the theme pairs with it. |
| `align` | select: `start`, `centre` | `start` | Tail and person at the leading edge, or centred |
| `class` | text |  | Extra classes on the figure |

| Slot | What it holds |
|---|---|
| default | What was said. Write the quotation marks if you want them. |

## `<c-quote.byline>`

Who said it: a small portrait, the name, and what they do or where it was published. The caption of every quote in the family.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where, under the name |
| `source` | text |  | The work it comes from: a book, a paper, a publication. Marked up as a citation. |
| `href` | text |  | Where the source can be read. Turns the source into a link. |
| `src` | text |  | A portrait of the person, shown in daisy-cotton's avatar. Square works best. |
| `align` | select: `start`, `centre` | `start` | Portrait beside the name, or stacked above it and centred |
| `size` | select: `md`, `lg` | `md` | How large the name and the line under it are set |
| `invert` | boolean | `False` | Leave the second line at the surrounding colour, for a dark or coloured surface |
| `class` | text |  | Extra classes on the caption |

## `<c-quote.card>`

A quotation in a card, with the person at the foot and an optional row of stars. Made to sit in a grid or a wall with others.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | A portrait of the person |
| `rating` | select: ``, `1`, `2`, `3`, `4`, `5` |  | How many stars out of five. Left empty, or given anything but a whole number from 1 to 5, there is no row of stars. |
| `variant` | select: `primary`, `secondary`, `accent`, `neutral` | `accent` | The colour of the filled stars |
| `class` | text |  | Extra classes on the card. A surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | What was said. Write the quotation marks if you want them. |

## `<c-quote.centred>`

One quotation, large and centred, across the full width of the page. For the one thing somebody said that you want read.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | A portrait of the person |
| `invert` | boolean | `False` | Light copy, for a dark background. Each background says whether it wants this. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | What was said. Write the quotation marks if you want them. |
| `background` | A background block, rendered into a layer behind the words |
| `logo` | Above the words. The mark of the company the person speaks for. |

## `<c-quote.mark>`

A quotation under one oversized quotation mark in a colour of the theme. The mark does the announcing, so the words need none of their own.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | A portrait of the person |
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-300` | `primary` | The colour of the mark |
| `align` | select: `start`, `centre` | `start` | Set from the leading edge, or centred |
| `size` | select: `md`, `lg` | `md` | How large the words are set |
| `class` | text |  | Extra classes on the figure |

| Slot | What it holds |
|---|---|
| default | What was said, without quotation marks |

## `<c-quote.pull>`

A quotation set off from the text around it by a rule down its leading edge. For the middle of an article.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | A portrait of the person |
| `variant` | select: `primary`, `secondary`, `accent`, `neutral`, `base-300` | `primary` | The colour of the rule |
| `size` | select: `md`, `lg` | `md` | How large the words are set |
| `class` | text |  | Extra classes on the figure |

| Slot | What it holds |
|---|---|
| default | What was said. Write the quotation marks if you want them. |

## `<c-quote.split>`

A picture of the person beside what they said, stacking to one column below the lg breakpoint.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `name` | text |  | Who said it |
| `role` | text |  | What they do and where |
| `source` | text |  | The work it comes from |
| `href` | text |  | Where the source can be read |
| `src` | text |  | The picture. It is cropped to a portrait, four wide by five tall. |
| `alt` | text |  | What the picture shows, for somebody who cannot see it. Leave empty when it adds nothing to the name. |
| `reverse` | boolean | `False` | Swap the columns at wide widths. No effect once the block has stacked. |
| `invert` | boolean | `False` | Light copy, for a dark background |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here. |

| Slot | What it holds |
|---|---|
| default | What was said. Write the quotation marks if you want them. |
| `background` | A background block, rendered into a layer behind the words |
| `media` | In place of the picture, when it is not a plain image: a video, a mockup, a card. |
| `logo` | Above the words. The mark of the company the person speaks for. |

## `<c-quote.wall>`

Many quotations at once, packed into columns so that long and short ones sit together without gaps.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading. Left empty, the wall has no header. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `columns` | select: `2`, `3`, `4` | `3` | How many columns at wide widths. One on a phone, two on a tablet. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | One card after another. Each is kept whole and never split across two columns. |

