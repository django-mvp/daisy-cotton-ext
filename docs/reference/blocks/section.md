# Section and columns

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Section and columns](../../developer/section.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-section>`](#c-section) | The outer shell of a region of a page: full width, with a background layer behind it and its content held to a chosen width. |
| [`<c-section.col>`](#c-sectioncol) | One column of a section. |

## `<c-section>`

The outer shell of a region of a page: full width, with a background layer behind it and its content held to a chosen width. Put section.col components in it and they sit side by side.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `height` | select: `content`, `screen` | `content` | content is as tall as what the section holds. screen is at least as tall as the window, with the content centred in it. |
| `flush` | boolean | `False` | Drop the room above and below the content, for columns that carry surfaces of their own and should meet the sections around them |
| `container` | select: `narrow`, `default`, `wide`, `full` | `default` | How wide the content may grow. The section itself, and its background, always span the page. narrow is a comfortable line of text. full runs to the edges of the page with no gutter, for columns that carry surfaces of their own. |
| `gap` | select: `none`, `sm`, `md`, `lg` | `md` | The room between columns, and between them once they have stacked |
| `align` | select: `stretch`, `start`, `center`, `end` | `stretch` | Where columns of different heights sit against each other |
| `reverse` | boolean | `False` | Run the columns the other way at wide widths, so the last one written comes first. No effect once they have stacked: on a phone the columns always read in the order written. |
| `invert` | boolean | `False` | Light copy, for a dark background. Each background says whether it wants this. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| default | The content. Anything at all, or one section.col for each column. |
| `background` | A background block, rendered into a layer behind the content |
| `header` | Above the columns, across the whole width. A heading for the section, usually. |

## `<c-section.col>`

One column of a section. Two of them make two columns, three make three. Below the lg breakpoint they stack in the order they are written.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `span` | number | `1` | How many shares of the width the column takes against its neighbours. A 2 beside a 3 is two fifths beside three fifths. |
| `align` | select: ``, `start`, `center`, `end` |  | Where this column sits against taller neighbours, when it should differ from the section's align |
| `class` | text |  | Extra classes on the column |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind this column alone. A plain surface colour goes in class instead. |
| default | What the column holds. Anything, including another section. |

