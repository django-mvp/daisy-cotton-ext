# daisy-cotton-ext

[![Tests](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/tests.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/tests.yml)
[![Build](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/build.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/build.yml)
[![Publish](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/publish.yml/badge.svg)](https://github.com/django-mvp/daisy-cotton-ext/actions/workflows/publish.yml)
[![Coverage](https://codecov.io/gh/django-mvp/daisy-cotton-ext/branch/main/graph/badge.svg)](https://codecov.io/gh/django-mvp/daisy-cotton-ext)
[![PyPI](https://img.shields.io/pypi/v/daisy-cotton-ext)](https://pypi.org/project/daisy-cotton-ext/)
[![Development status](https://img.shields.io/pypi/status/daisy-cotton-ext)](https://pypi.org/project/daisy-cotton-ext/)
[![Python](https://img.shields.io/pypi/pyversions/daisy-cotton-ext)](https://pypi.org/project/daisy-cotton-ext/)
[![Django](https://img.shields.io/pypi/djversions/daisy-cotton-ext)](https://pypi.org/project/daisy-cotton-ext/)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Licence](https://img.shields.io/github/license/django-mvp/daisy-cotton-ext)](https://github.com/django-mvp/daisy-cotton-ext/blob/main/LICENSE)

Extended components and page blocks for django-cotton and daisyUI, built on daisy-cotton.

Built on [django-cotton](https://django-cotton.com/) and [daisyUI](https://daisyui.com/). [daisy-cotton](https://github.com/django-mvp/daisy-cotton) holds one Cotton component for each daisyUI component. This package holds what is built on top of those, and it comes in two kinds:

- **Extended components**: single components that go further than their daisyUI counterpart, such as a card with more structure than `card` gives you.
- **Page blocks**: whole regions of a public-facing page, such as a hero, ready to drop in.

The blocks came first, and they are what is built so far.

Component libraries in this space cover the application: navigation, forms, tables, dialogs. They stop at the pages that sit in front of it — the landing page, the pricing page, the sign-up pitch. Those get assembled by hand out of raw utility classes, in every project, every time.

Blocks are configured through attributes and take their colours from whatever daisyUI theme the project already runs, so a page built from them re-themes with the rest of the site.

The [documentation](https://github.com/django-mvp/daisy-cotton-ext/blob/main/docs/index.md) has a guide for each family of blocks and a reference for every block.

## Contents

- [Status](#status)
- [Scope & philosophy](#scope--philosophy)
- [Requirements](#requirements)
- [Install](#install)
- [Blocks](#blocks)
- [Contributing](#contributing)
- [Changelog](#changelog)
- [License](#license)

## Status

Fourteen families are built: the section and its columns, the heading, heroes, backgrounds, text effects, reveals, quotes, stats, footers, logos, the marquee, points, sign-in pages and sign-up pages. Nothing here is stable. Block names, attributes and the set of classes the stylesheet emits all change between minor versions, and the [CHANGELOG](https://github.com/django-mvp/daisy-cotton-ext/blob/main/CHANGELOG.md) is how a project finds out.

## Scope & philosophy

**What this is.** A presentation-only library of extended components and page blocks. Templates, a stylesheet, and the small amount of JavaScript some blocks need. Blocks are configured through attributes and themed by whatever daisyUI theme the project runs, so a page built from them never pins a literal colour into the markup.

**What this deliberately is not.**

- **Not an application.** No models, no views, no forms, no URLs, no migrations. A block's content comes from the template author, never from a queryset.
- **Not a CSS framework.** No daisyUI plugin, no theme layer, no preflight. Those come from the project.
- **Not the base components.** A component that maps one-to-one onto a daisyUI component belongs in [daisy-cotton](https://github.com/django-mvp/daisy-cotton). What lives here adds to one or combines several.
- **Not application chrome.** Navigation, forms, tables and CRUD pages take their content from the application, and they are somebody else's job.
- **Not a fixed catalogue.** The set of blocks grows as new ones are designed. There is no taxonomy to fill in.
- **Not page templates.** Blocks only. You pick the ones you want and assemble the page yourself. There is no one-tag landing page.

**Tie-breaks.** When two of these pull against each other: theme-driven beats hard-coded, a block that composes existing daisyUI markup beats one that invents its own, and leaving a job to the project beats doing it here.

The directions the package works toward are in [GOALS.md](https://github.com/django-mvp/daisy-cotton-ext/blob/main/GOALS.md), and the order they are being built in is in the [roadmap](https://github.com/django-mvp/daisy-cotton-ext/blob/main/docs/ROADMAP.md).

## Requirements

- Python 3.12+
- Django 5.2, 6.0 or 6.1
- django-cotton 2.6+
- [daisy-cotton](https://github.com/django-mvp/daisy-cotton) 0.4.0 or later, below 0.5, installed with this package
- daisyUI 5, loaded by the project

daisyUI is a hard requirement and this package does not ship it. Any project already running daisyUI satisfies it, whether through its own Tailwind build or through a package that provides one, such as [django-mvp](https://github.com/django-mvp/django-mvp).

## Install

```bash
pip install daisy-cotton-ext
```

Add it to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...,
    "django_cotton",
    "daisy_cotton",
    "daisy_cotton_ext",
]
```

`daisy_cotton` holds the base components some of these are built from, such as the avatar beside a quotation's name. A project that already has a component of the same name, its own or another package's, keeps it: Django uses the first one it finds in `INSTALLED_APPS` order.

Then load its stylesheet after the one carrying daisyUI:

```html
<link rel="stylesheet" href="{% static 'css/your-daisyui-build.css' %}">
<link rel="stylesheet" href="{% static 'css/daisy-cotton-ext.css' %}">
```

The two stylesheets do different jobs. Yours carries daisyUI, its themes and Tailwind's preflight. This one carries the plain Tailwind utilities the blocks need and which your build has no way to know about, because it scans your source and these templates live in site-packages.

Every class in this stylesheet is prefixed `dce:`, as in `dce:flex` and `dce:lg:grid-cols-2`, so none of them shares a name with a class in your build and neither stylesheet can override the other's utilities. Link them in the order shown. The other order is tested and works against a Tailwind 4 build, but yours first is the one to rely on.

A class you pass to a block yourself, through its `class` attribute or inside a slot, is yours and comes from your build. This stylesheet emits nothing unprefixed.

Blocks are then available as Cotton tags:

```html
<c-hero.centred title="Ship it on Friday">
  ...
</c-hero.centred>
```

## Blocks

The [developer guide](https://github.com/django-mvp/daisy-cotton-ext/blob/main/docs/developer/index.md) has a page for each family of blocks, and the [reference](https://github.com/django-mvp/daisy-cotton-ext/blob/main/docs/reference/index.md) lists every block with its attributes and slots.

## Contributing

Development setup, building the stylesheet and the rules changes are held to are in [CONTRIBUTING.md](https://github.com/django-mvp/daisy-cotton-ext/blob/main/CONTRIBUTING.md).

## Changelog

Every release is recorded in [CHANGELOG.md](https://github.com/django-mvp/daisy-cotton-ext/blob/main/CHANGELOG.md).

## License

[MIT](https://github.com/django-mvp/daisy-cotton-ext/blob/main/LICENSE)
