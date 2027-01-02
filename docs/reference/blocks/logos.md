# Logos

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Logos](../../developer/logos-and-the-marquee.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-logos.belt>`](#c-logosbelt) | One line of logos moving across the page under a short heading. |
| [`<c-logos.inline>`](#c-logosinline) | A slim band: a few words on the left and the logos passing on the right. |
| [`<c-logos.logo>`](#c-logoslogo) | One organisation's logo, held to a common height beside its neighbours, and a link when it is given somewhere to go. |
| [`<c-logos.rows>`](#c-logosrows) | Several lines of logos, each travelling the other way from the one above. |
| [`<c-logos.split>`](#c-logossplit) | The case for joining on one side and the organisations who already have on the other, passing in rows. |
| [`<c-logos.tier>`](#c-logostier) | One level of sponsors inside logos.tiers: its name on the left and its logos passing on the right. |
| [`<c-logos.tiers>`](#c-logostiers) | Sponsors by level: a labelled line of logos for each, the top level drawn largest. |
| [`<c-logos.tile>`](#c-logostile) | A logo on a card of its own, with the organisation's name and a line about it underneath. |

## `<c-logos.belt>`

One line of logos moving across the page under a short heading. The usual way to show who sponsors, funds or uses a project.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the logos. On its own it is the whole heading: Supported by. |
| `title` | text |  | A full heading, for a belt that is a section in its own right |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `tone` | select: `original`, `muted`, `ink` | `original` | How the logos are drawn. original is each file as it is. muted is grey until the pointer reaches it. ink is each logo's shape in the text colour, which holds on every theme. |
| `logo-size` | select: `sm`, `md`, `lg`, `xl` | `md` | How tall the logos are |
| `speed` | number | `1` | How quickly the belt travels, as a multiple: 2 is twice as fast, 0.5 half |
| `reverse` | boolean | `False` | Travel from left to right |
| `container` | select: `default`, `wide`, `full` | `default` | How wide the belt runs. full takes it to the edges of the page. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Left empty, it is a translated Pause the moving logos. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The logos, or logo tiles, in the order they pass |

## `<c-logos.inline>`

A slim band: a few words on the left and the logos passing on the right. It sits straight under a hero without becoming a section of its own.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `label` | text |  | The words beside the logos. Left empty, they are a translated Supported by. |
| `tone` | select: `original`, `muted`, `ink` | `muted` | How the logos are drawn. original is each file as it is. muted is grey until the pointer reaches it. ink is each logo's shape in the text colour, which holds on every theme. |
| `logo-size` | select: `sm`, `md`, `lg` | `sm` | How tall the logos are |
| `speed` | number | `1` | How quickly the logos travel, as a multiple: 2 is twice as fast, 0.5 half |
| `reverse` | boolean | `False` | Travel from left to right |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Left empty, it is a translated Pause the moving logos. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The logos, in the order they pass |

## `<c-logos.logo>`

One organisation's logo, held to a common height beside its neighbours, and a link when it is given somewhere to go.

| Attribute | Type | What it does |
|---|---|---|
| `src` | text | Address of the logo image. An SVG or a PNG with a clear background sits best. |
| `name` | text | The organisation's name. It is the image's text, and what a screen reader says. |
| `href` | text | Where the logo leads. Left out, the logo is not a link. |
| `tone` | select: ``, `original`, `muted`, `ink` | How the logo is drawn. original is the file as it is. muted is grey and quiet until the pointer reaches it. ink is the logo's shape in the colour of the text around it, which is the one that holds on every theme. Left out, the logo takes the tone of the block it is in. |
| `size` | select: ``, `sm`, `md`, `lg`, `xl` | How tall the logo is. Left out, it takes the size of the block it is in. |
| `class` | text | Extra classes on the logo's outer element |

## `<c-logos.rows>`

Several lines of logos, each travelling the other way from the one above. For when there are too many organisations for one line, or to give the section some weight.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading. Left empty with no eyebrow, the block has no header. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `tone` | select: `original`, `muted`, `ink` | `original` | How the logos are drawn. original is each file as it is. muted is grey until the pointer reaches it. ink is each logo's shape in the text colour, which holds on every theme. |
| `logo-size` | select: `sm`, `md`, `lg`, `xl` | `md` | How tall the logos are |
| `container` | select: `default`, `wide`, `full` | `wide` | How wide the rows run. full takes them to the edges of the page. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Left empty, it is a translated Pause the moving logos. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | One marquee for each row. Every second one runs the other way without being told to. Give them slightly different speeds and the rows stop looking like one sheet. |

## `<c-logos.split>`

The case for joining on one side and the organisations who already have on the other, passing in rows. For the place on a page that asks for a new sponsor or member.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `tone` | select: `original`, `muted`, `ink` | `original` | How the logos are drawn. original is each file as it is. muted is grey until the pointer reaches it. ink is each logo's shape in the text colour, which holds on every theme. |
| `logo-size` | select: `sm`, `md`, `lg` | `md` | How tall the logos are |
| `reverse` | boolean | `False` | Put the logos on the left at wide widths. On a phone the words always come first. |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Left empty, it is a translated Pause the moving logos. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | One marquee for each row of logos. Every second one runs the other way. |
| `actions` | Under the words: the way to join |

## `<c-logos.tier>`

One level of sponsors inside logos.tiers: its name on the left and its logos passing on the right.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `label` | text |  | The level's name: Gold, Founding partners |
| `note` | text |  | A quiet line under the name: what the level gives, or what it costs |
| `logo-size` | select: `sm`, `md`, `lg`, `xl` | `md` | How tall this level's logos are. Step down a size with each level. |
| `speed` | number | `1` | How quickly this level travels, as a multiple |
| `class` | text |  | Extra classes on the row |

| Slot | What it holds |
|---|---|
| default | This level's logos |

## `<c-logos.tiers>`

Sponsors by level: a labelled line of logos for each, the top level drawn largest. The shape an open source project's sponsors page usually takes.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the heading |
| `title` | text |  | The heading. Left empty with no eyebrow, the block has no header. |
| `lead` | text |  | The supporting sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `2` | Heading level |
| `tone` | select: `original`, `muted`, `ink` | `original` | How the logos are drawn. original is each file as it is. muted is grey until the pointer reaches it. ink is each logo's shape in the text colour, which holds on every theme. |
| `size` | select: `sm`, `md`, `lg` | `md` | How much vertical room the block takes |
| `controls` | boolean | `True` | Draw the pause control. Turn it off only when the page gives another way to stop the movement: without one, a keyboard or touch-screen visitor cannot. |
| `pause` | text |  | The name of the pause control, for a screen reader. Left empty, it is a translated Pause the moving logos. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | One logos.tier for each level, highest first |
| `actions` | Under the last level: the way to join them |

## `<c-logos.tile>`

A logo on a card of its own, with the organisation's name and a line about it underneath. For logos that differ too much in shape or colour to sit in a bare row.

| Attribute | Type | What it does |
|---|---|---|
| `src` | text | Address of the logo image |
| `name` | text | The organisation's name, shown under the logo |
| `note` | text | A line under the name: what they give, or since when |
| `href` | text | Where the card leads. Left out, the card is not a link. |
| `class` | text | Extra classes on the card |

