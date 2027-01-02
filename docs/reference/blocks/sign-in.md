# Sign-in pages

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Sign-in pages](../../developer/sign-in-and-sign-up.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-sign-in.centred>`](#c-sign-incentred) | A card in the middle of the screen with the logo above it. |
| [`<c-sign-in.floating>`](#c-sign-infloating) | One background across the whole screen, a line of copy on it, and the form in a translucent card floating at the trailing edge. |
| [`<c-sign-in.providers>`](#c-sign-inproviders) | A wide card in two panes: the brand in the theme's primary colour, and beside it the one-press ways in. |
| [`<c-sign-in.split>`](#c-sign-insplit) | The form in one half of the screen and a brand pane in the other. |
| [`<c-sign-in.stepped>`](#c-sign-instepped) | One question to a screen, in large type, with the logo in a bar across the top. |

## `<c-sign-in.centred>`

A card in the middle of the screen with the logo above it. The quiet default, over any background.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Sign in` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the card |
| `logo` | The application's logo, above the card. An image or inline SVG, usually inside a link home. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the card. The link to the sign-up page, usually. |
| default | The application's own sign-in form, with its fields, its errors and its submit button. |

## `<c-sign-in.floating>`

One background across the whole screen, a line of copy on it, and the form in a translucent card floating at the trailing edge.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Sign in` | The card's heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the card's heading |
| `headline` | text |  | The large line written on the background. Shown from the lg breakpoint up. |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Level of the card's heading. The headline on the background is a paragraph, so the page keeps one heading. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `invert` | boolean | `False` | Light copy on the background, for a dark surface. The card keeps the theme's own colours. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-neutral. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind everything |
| `logo` | The application's logo, written on the background at the top. With invert it needs to read on a dark surface. |
| `aside` | Under the headline. A release note, a rating, a line of small print. Shown from the lg breakpoint up. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the card. The link to the sign-up page, usually. |
| default | The application's own sign-in form, with its fields, its errors and its submit button. |

## `<c-sign-in.providers>`

A wide card in two panes: the brand in the theme's primary colour, and beside it the one-press ways in. The form waits behind a disclosure.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Sign in` | The heading, in the brand pane. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `disclosure` | text |  | The line that opens the form. Left empty, it is a translated Use your email and password. |
| `open` | boolean | `False` | Start with the form showing. Set it when the form comes back with errors. |
| `surface` | text | `dce:bg-primary dce:text-primary-content` | Surface and text colour of the brand pane |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the card |
| `logo` | The application's logo, at the top of the brand pane. It needs to read on the pane's colour. |
| `aside` | The foot of the brand pane. One line of reassurance. |
| `providers` | The buttons this layout is for: third-party providers, a passkey, an emailed code |
| `footer` | Under the disclosure. The link to the sign-up page, usually. |
| default | The application's own sign-in form. Folded away until asked for. |

## `<c-sign-in.split>`

The form in one half of the screen and a brand pane in the other. Below the lg breakpoint the pane goes and the form has the page.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Welcome back` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `reverse` | boolean | `False` | Put the brand pane on the leading edge |
| `surface` | text | `dce:bg-neutral dce:text-neutral-content` | Surface and text colour of the brand pane |
| `class` | text |  | Extra classes on the outer section |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the brand pane only |
| `logo` | The application's logo, at the top of the form column so it is still there when the pane is not |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the form column. The link to the sign-up page, usually. |
| `aside` | What the brand pane says. A quotation, a release note, a picture. Decoration only: it is not shown on a narrow screen. |
| default | The application's own sign-in form, with its fields, its errors and its submit button. |

## `<c-sign-in.stepped>`

One question to a screen, in large type, with the logo in a bar across the top. For asking who somebody is before asking how they want to prove it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the question. Where the reader is: Step 1 of 2. |
| `title` | text | `What is your email address?` | The question. Use the title slot when it contains markup, which it does when it is the label of the field below it. |
| `lead` | text |  | The sentence under the question |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the answer and the provider buttons. Left empty, it is a translated or. |
| `class` | text |  | Extra classes on the outer section |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the page |
| `logo` | The application's logo, at the leading end of the top bar |
| `nav` | The trailing end of the top bar. The link to the sign-up page, or the way back a step. |
| `providers` | Buttons that skip the question: third-party providers, a passkey. Drawn under the answer. |
| `footer` | Small print under everything |
| default | One field and its button, or the list of ways to continue. |

