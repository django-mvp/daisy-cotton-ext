# daisy-cotton-ext

daisy-cotton-ext is a set of page blocks and extended components for [django-cotton](https://django-cotton.com/) and [daisyUI](https://daisyui.com/), built on [daisy-cotton](https://github.com/django-mvp/daisy-cotton). Where daisy-cotton has one component for each daisyUI component, this package has the larger pieces of a public-facing page: heroes, backgrounds, quotes, statistics, footers, logo belts, and sign-in and sign-up pages. Blocks are configured through attributes, take their colours from the daisyUI theme your project already runs, and are templates plus one stylesheet. The package has no models, views, URLs or migrations.

## Features

- [Section and columns](developer/section.md): the shell of a region of a page, and the columns inside it.
- [Heading](developer/heading.md): the eyebrow, title and lead that open a section.
- [Heroes](developer/heroes.md): centred, split, showcase and highlight arrangements.
- [Backgrounds](developer/backgrounds.md): ten backgrounds, some of them moving, for any block's `background` slot.
- [Text effects](developer/text-effects.md): spans that give a few words a gradient, glow, shimmer and more.
- [Reveals](developer/reveals.md): bring content in as the reader scrolls to it or points at it.
- [Quotes](developer/quotes.md): what somebody said and who said it.
- [Stats](developer/stats.md): figures with trends, progress and a count-up.
- [Footers](developer/footers.md): closing blocks for a page.
- [Logos and the marquee](developer/logos-and-the-marquee.md): sponsors and partners on a moving belt.
- [Sign in and sign up](developer/sign-in-and-sign-up.md): whole-page layouts for the two pages in front of an application.
- [Points](developer/points.md): a short list of reasons.

## Requirements

- Python 3.12 or later
- Django 5.2, 6.0 or 6.1
- django-cotton 2.6 or later
- daisy-cotton 0.4.0 or later, below 0.5, installed with this package
- daisyUI 5, loaded by your project

## Installation

```bash
pip install daisy-cotton-ext
```

```python
# settings.py
INSTALLED_APPS = [
    ...,
    "django_cotton",
    "daisy_cotton",
    "daisy_cotton_ext",
]
```

```html
<link rel="stylesheet" href="{% static 'css/your-daisyui-build.css' %}">
<link rel="stylesheet" href="{% static 'css/daisy-cotton-ext.css' %}">
```

[Installation](developer/installation.md) explains each step.

## An example

```html
<c-hero.centred title="Ship it on Friday" lead="Blocks for the pages in front of your app.">
  <c-slot name="actions">
    <a class="btn btn-primary btn-lg" href="{% url 'signup' %}">Get started</a>
  </c-slot>
</c-hero.centred>
```

This draws a centred hero with a title, a lead line and a call-to-action button.

## Next steps

- [Developer guide](developer/index.md): one page for each family of blocks.
- [Reference](reference/index.md): every block with its attributes and slots, the template filter and the stylesheet.

## About the project

- [GOALS.md](../GOALS.md): the directions the package works toward.
- [CONTEXT.md](../CONTEXT.md): the domain model and the terms used in code and issues.
- [CONSTITUTION.md](../CONSTITUTION.md): the rules the package is built under.
- [CHANGELOG.md](../CHANGELOG.md): what changed in each release.

## Support

Report a problem or ask a question in the [issue tracker](https://github.com/django-mvp/daisy-cotton-ext/issues).

## Licence

MIT. See [LICENSE](../LICENSE).
