# Template filter

Load the library with `{% load text_effects %}`. The text-effect blocks use it, and your own components can too.

## `plain`

`{{ value|plain }}`

Returns a line as the characters a reader sees, with any escaping undone. An attribute written as `text="{{ title }}"` reaches a component already escaped, and one written as `:text="title"` does not. A block that splits a line into letters would put `&amp;` on the page as five characters from the first, so it passes the line through `plain` first. The result is an ordinary string, which a template escapes again wherever it writes it out.

| Input | Output |
|---|---|
| A string marked safe (already escaped) | The string with HTML escapes undone: `Fish &amp; chips` becomes `Fish & chips` |
| Any other value | `str(value)`, unchanged |
