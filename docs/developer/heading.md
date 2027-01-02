# Heading

`<c-heading>` is the three lines that open most sections and heroes: a short line above, the heading, and a sentence under it. Any of them can be left out, and with none it renders nothing.

```html
<c-heading eyebrow="Included in every plan" title="What you get on day one" lead="Nothing here is held back for a larger plan." />
```

| Attribute | Default | What it does |
|---|---|---|
| `eyebrow` | — | A short line above the heading |
| `title` | — | The heading. Use a `title` slot instead when it contains markup |
| `lead` | — | The supporting sentence under it |
| `level` | `2` | Heading level. It never changes how large the heading looks |
| `size` | `md` | How large the heading is set: `md` opens a section, `lg` and `xl` open a page |
| `align` | `center` | Which edge the words sit against: `start`, `center` or `end`. `none` sets nothing, so they follow the text alignment around them |
| `invert` | off | Light copy, for a dark background |
| `class` | — | Extra classes on the wrapper |
