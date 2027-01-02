# Auth panel

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Auth panel](../../developer/sign-in-and-sign-up.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-auth.panel>`](#c-authpanel) | The inside of every sign-in and sign-up page: a heading, the buttons that skip the form, a divider, the form, and a foot. |

## `<c-auth.panel>`

The inside of every sign-in and sign-up page: a heading, the buttons that skip the form, a divider, the form, and a foot. With or without a card around it.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Sign in` | The heading. Use the title slot instead when it contains markup. |
| `lead` | text |  | The sentence under the heading |
| `level` | select: `1`, `2`, `3`, `4`, `5`, `6` | `1` | Heading level |
| `size` | select: `md`, `lg` | `md` | How large the heading is set |
| `align` | select: `start`, `center` | `start` | Where the heading and the foot sit |
| `divider` | text |  | The word between the provider buttons and the form. Left empty, it is a translated or. |
| `card` | boolean | `False` | Draw a card around the panel |
| `surface` | text | `dce:bg-base-100 dce:shadow-xl` | Surface classes of the card. No effect without card. |
| `class` | text |  | Extra classes on the panel's outer element |

| Slot | What it holds |
|---|---|
| `providers` | Buttons that skip the form, one full-width button each: third-party providers, a passkey, an emailed code |
| `footer` | The foot of the panel. The link across to the other page, or the terms. |
| default | The application's own form, with its fields, its errors and its submit button. |

