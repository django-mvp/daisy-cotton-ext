# Points

The blocks below are written from each block's own annotation, the text `python manage.py cotton_components --show <name>` prints. The guide page [Points](../../developer/points.md) shows how to use them.

| Block | What it is |
|---|---|
| [`<c-points>`](#c-points) | A short list of reasons, for the side of a sign-up page. |
| [`<c-points.point>`](#c-pointspoint) | One reason, used inside points: a mark, a few words in bold, and a sentence. |

## `<c-points>`

A short list of reasons, for the side of a sign-up page. Fill it with points.point components.

| Attribute | Type | What it does |
|---|---|---|
| `class` | text | Extra classes on the list |

| Slot | What it holds |
|---|---|
| default | One points.point for each reason. |

## `<c-points.point>`

One reason, used inside points: a mark, a few words in bold, and a sentence.

| Attribute | Type | Default | What it does |
|---|---|---|---|
| `title` | text | `Ten minutes to set up.` | The words in bold |
| `class` | text |  | Extra classes on the list item |

| Slot | What it holds |
|---|---|
| `mark` | The mark before the words, in place of the tick. An icon. |
| default | What follows the bold words. |

