# Sign-up pages

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Sign-up pages](../../developer/sign-in-and-sign-up.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-sign-up.bento>`](#c-sign-upbento) | The form as the tall middle tile of a grid, with the reasons to sign up in the tiles around it. |
| [`<c-sign-up.pitch>`](#c-sign-uppitch) | The case for signing up beside the form that does it. |
| [`<c-sign-up.showcase>`](#c-sign-upshowcase) | The form on one side and the product itself on the other, running off the edge of the screen. |
| [`<c-sign-up.stepped>`](#c-sign-upstepped) | Signing up as a short run of steps, with the run drawn across the top so the reader can see how far there is to go. |

## `<c-sign-up.bento>`

The form as the tall middle tile of a grid, with the reasons to sign up in the tiles around it. On a narrow screen the form comes first and the tiles follow.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Create your account` | The heading of the form tile. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the grid |
| `logo` | The application's logo, at the leading end of the top bar |
| `nav` | The trailing end of the top bar. The link to the sign-in page. |
| `tiles` | The tiles around the form. Four fill the grid: each direct child is one tile, so write four cards. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the form tile. The terms the reader is agreeing to. |
| default | The application's own sign-up form, with its fields, its errors and its submit button. |

## `<c-sign-up.pitch>`

The case for signing up beside the form that does it. On a narrow screen the headline stays above the form and the rest of the case moves below it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `eyebrow` | text |  | Short line above the headline |
| `headline` | text | `Know what shipped before your customers do` | The page's heading: the reason to sign up. Use the headline slot instead when it contains markup. |
| `lead` | text |  | The sentence under the headline |
| `title` | text | `Create your account` | The heading of the form card, one level below the headline |
| `level` | select: `1`, `2`, `3`, `4`, `5` | `1` | Level of the headline. The card's heading is drawn one level down. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the page |
| `logo` | The application's logo, at the leading end of the top bar |
| `nav` | The trailing end of the top bar. The link to the sign-in page. |
| `points` | The case, under the headline. A points component, a quote, a row of customer logos. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the card. The terms the reader is agreeing to. |
| default | The application's own sign-up form, with its fields, its errors and its submit button. |

## `<c-sign-up.showcase>`

The form on one side and the product itself on the other, running off the edge of the screen. For when the best argument is a look at what is behind the door.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Create your account` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `caption` | text |  | The line above the picture, in the media pane |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `surface` | text | `dce:bg-base-200` | Surface and text colour of the media pane |
| `class` | text |  | Extra classes on the outer section |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the media pane only |
| `logo` | The application's logo, at the top of the form column so it is still there when the pane is not |
| `nav` | Opposite the logo. The link to the sign-in page. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | Under the form. The terms the reader is agreeing to. |
| `media` | The picture: a screenshot or a mockup of the application. Decoration only, hidden below the lg breakpoint, and it is cropped at the trailing edge and the foot. |
| default | The application's own sign-up form, with its fields, its errors and its submit button. |

## `<c-sign-up.stepped>`

Signing up as a short run of steps, with the run drawn across the top so the reader can see how far there is to go. One card, one step at a time.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Create your account` | The heading of the current step. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level. 1 is right when this is the whole page. |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `class` | text |  | Extra classes on the outer section. A plain surface colour goes here: bg-base-200. |

| Slot | What it holds |
|---|---|
| `background` | A background block, rendered into a layer behind the page |
| `logo` | The application's logo, centred above the steps |
| `steps` | The run of steps, drawn between the logo and the card. A steps component from daisy-cotton, or any ordered list. |
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | Under the card. The link to the sign-in page, or the way back a step. |
| default | The current step's form, with its fields, its errors and its submit button. |

