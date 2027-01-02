# Installation

This page installs daisy-cotton-ext in a Django project and says what each step sets up.

## Install the package

```bash
pip install daisy-cotton-ext
```

The package needs Python 3.12 or later, Django 5.2, 6.0 or 6.1, and django-cotton 2.6 or later. It depends on [daisy-cotton](https://github.com/django-mvp/daisy-cotton) 0.4.0 or later, below 0.5, and pip installs it with it.

## Add the apps

```python
INSTALLED_APPS = [
    ...,
    "django_cotton",
    "daisy_cotton",
    "daisy_cotton_ext",
]
```

`django_cotton` turns each template under a `cotton/` folder into a `<c-name>` tag. `daisy_cotton` holds the base components some blocks are built from, such as the avatar beside a quotation's name. `daisy_cotton_ext` holds the blocks. The package has no models, so there is nothing to migrate.

## Load daisyUI

daisyUI 5 has to be on the page, through your own Tailwind build or through a package that provides one, such as [django-mvp](https://github.com/django-mvp/django-mvp). This package does not ship daisyUI, its themes or Tailwind's preflight.

## Link the stylesheet

Link the package's stylesheet after the one that carries daisyUI:

```html
<link rel="stylesheet" href="{% static 'css/your-daisyui-build.css' %}">
<link rel="stylesheet" href="{% static 'css/daisy-cotton-ext.css' %}">
```

The two files do different jobs. Yours carries daisyUI, its themes and Tailwind's preflight. This one carries the plain Tailwind utilities the blocks need, which your build cannot know about because it scans your source and these templates live in site-packages. The package commits the built file, so installing needs no Node toolchain.

Every class in this stylesheet is prefixed `dce:`, as in `dce:flex` and `dce:lg:grid-cols-2`, so none shares a name with a class in your build and neither stylesheet overrides the other's utilities. Link yours first, which is the order to rely on. The other order is tested and works against a Tailwind 4 build.

A class you pass to a block through its `class` attribute, or write inside a slot, is yours and comes from your build. This stylesheet emits nothing unprefixed. See the [stylesheet reference](../reference/stylesheet.md).

## Check it works

```html
<c-hero.centred title="Ship it on Friday" />
```

The page shows a centred heading. If the tag appears as literal text, `django_cotton` is missing from `INSTALLED_APPS`. If the block is unstyled, the stylesheet is not linked, or daisyUI is not loaded.

To see every block, clone the repository and run `uv run python manage.py runserver`, which serves the example project and its component gallery.
