# Footers

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Footers](../../developer/footers.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-footer.banner>`](#c-footerbanner) | A footer that asks for one last thing before it lists the links: a heading and a form or a button across the top, the columns of links under it, and the logo on the copyright line. |
| [`<c-footer.brand>`](#c-footerbrand) | Who the site belongs to, for the corner of a footer: a logo, a sentence under it, and a row for social links. |
| [`<c-footer.centred>`](#c-footercentred) | Everything on the centre line: the logo, one row of links, the social links, the copyright line. |
| [`<c-footer.columns>`](#c-footercolumns) | The full footer: the brand in one corner, columns of links beside it, and the copyright line underneath. |
| [`<c-footer.legal>`](#c-footerlegal) | The last line of a footer: the copyright notice at one end and the small links at the other. |
| [`<c-footer.slim>`](#c-footerslim) | One line: the logo and copyright notice at one end, a few links and the social links at the other. |

## `<c-footer.banner>`

A footer that asks for one last thing before it lists the links: a heading and a form or a button across the top, the columns of links under it, and the logo on the copyright line.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Release notes, once a month` | The heading of the banner. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `2`, `3`, `4`, `5`, `6` | `2` | Heading level. It changes what the heading is, never how large it looks. |
| `notice` | text |  | The copyright line: © 2026 Meridian GmbH |
| `container` | select: `default`, `wide` | `default` | How wide the content may grow. Match the sections above it. |
| `invert` | boolean | `False` | Light copy, for a dark surface such as bg-neutral |
| `class` | text |  | Extra classes on the footer's surface. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The columns of links: one of daisy-cotton's footer.nav for each. |
| `actions` | What the banner asks for, beside the heading. Your application's own form, or a button. |
| `logo` | The logo or wordmark, at the start of the copyright line |
| `social` | Social links at the end of the copyright line, as daisy-cotton buttons. An icon-only button needs an aria-label. |
| `legal` | The small links on the copyright line: privacy, terms, imprint |
| `background` | A background block, rendered into a layer behind the footer |

## `<c-footer.brand>`

Who the site belongs to, for the corner of a footer: a logo, a sentence under it, and a row for social links. Any of the three can be left out.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `tagline` | text |  | The sentence under the logo: what the product is, in one line |
| `align` | select: `start`, `centre` | `start` | Against the start edge, or stacked and centred |
| `invert` | boolean | `False` | Leave the tagline at the surrounding colour, for a dark or coloured surface |
| `class` | text |  | Extra classes on the wrapper |

| Slot | What it holds |
|---|---|
| `logo` | The logo or wordmark. Write the link to the home page yourself. |
| default | Under the tagline. Social links as daisy-cotton buttons, usually. An icon-only button needs an aria-label. |

## `<c-footer.centred>`

Everything on the centre line: the logo, one row of links, the social links, the copyright line. For a site whose footer has a handful of links and no need of columns.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `tagline` | text |  | The sentence under the logo |
| `notice` | text |  | The copyright line: © 2026 Meridian GmbH |
| `label` | text |  | The name assistive technology gives the row of links. Left empty, it is a translated Footer. |
| `container` | select: `default`, `wide` | `default` | How wide the content may grow. Match the sections above it. |
| `invert` | boolean | `False` | Light copy, for a dark surface such as bg-neutral |
| `class` | text |  | Extra classes on the footer's surface. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The links, in one row that wraps. Up to seven or so: more wants columns. |
| `logo` | The logo or wordmark, above the links |
| `social` | Social links under the row of links, as daisy-cotton buttons. An icon-only button needs an aria-label. |
| `legal` | The small links under the copyright line: privacy, terms, imprint |
| `background` | A background block, rendered into a layer behind the footer |

## `<c-footer.columns>`

The full footer: the brand in one corner, columns of links beside it, and the copyright line underneath. For a site with more pages than its navigation bar can hold.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `tagline` | text |  | The sentence under the logo |
| `notice` | text |  | The copyright line: © 2026 Meridian GmbH |
| `container` | select: `default`, `wide` | `default` | How wide the content may grow. Match the sections above it. |
| `invert` | boolean | `False` | Light copy, for a dark surface such as bg-neutral |
| `class` | text |  | Extra classes on the footer's surface. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The columns of links: one of daisy-cotton's footer.nav for each. Three or four read best. |
| `logo` | The logo or wordmark, in the brand corner |
| `social` | Social links under the tagline, as daisy-cotton buttons. An icon-only button needs an aria-label. |
| `legal` | The small links at the end of the copyright line: privacy, terms, imprint |
| `background` | A background block, rendered into a layer behind the footer |

## `<c-footer.legal>`

The last line of a footer: the copyright notice at one end and the small links at the other. Stacks on a phone.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `notice` | text |  | The copyright line: © 2026 Meridian GmbH |
| `label` | text |  | The name assistive technology gives the group of links. Left empty, it is a translated Legal. |
| `align` | select: `between`, `centre` | `between` | Notice and links at opposite ends, or stacked and centred |
| `divided` | boolean | `False` | Draw a rule above the line, for when it closes a taller footer |
| `invert` | boolean | `False` | Leave the line at the surrounding colour, for a dark or coloured surface |
| `class` | text |  | Extra classes on the wrapper |

| Slot | What it holds |
|---|---|
| default | The small links: privacy, terms, imprint. |
| `start` | Before the notice. A logo, when the footer has no brand corner. |
| `end` | After the links. Social links, or a language or theme picker. |

## `<c-footer.slim>`

One line: the logo and copyright notice at one end, a few links and the social links at the other. For application pages and anywhere the footer should stay out of the way.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `notice` | text |  | The copyright line: © 2026 Meridian GmbH |
| `label` | text |  | The name assistive technology gives the row of links. Left empty, it is a translated Footer. |
| `container` | select: `default`, `wide` | `default` | How wide the content may grow. Match the sections above it. |
| `invert` | boolean | `False` | Light copy, for a dark surface such as bg-neutral |
| `class` | text |  | Extra classes on the footer's surface. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The links. Four or five at most: the line has to stay a line. |
| `logo` | The logo or wordmark, before the notice. Small: it shares the line. |
| `social` | Social links at the far end, as daisy-cotton buttons. An icon-only button needs an aria-label. |

