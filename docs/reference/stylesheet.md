# Stylesheet

The package ships one stylesheet, `daisy_cotton_ext/static/css/daisy-cotton-ext.css`, served as `css/daisy-cotton-ext.css` by Django's static files. It is committed built, so installing needs no Node toolchain.

## What it contains

The plain Tailwind utilities the blocks' templates use, and nothing else. daisyUI, its themes and Tailwind's preflight come from your project's own stylesheet. The file exists because your build scans your source, and these templates live in site-packages, where it does not look.

## How its classes are named

Every utility in it carries the prefix `dce:`, as in `dce:flex` and `dce:md:py-16`. daisyUI classes are written without it. The package emits nothing unprefixed, so no class in it shares a name with one in your build, and neither stylesheet overrides the other's utilities.

## Order

Link it after the stylesheet that carries daisyUI:

```html
<link rel="stylesheet" href="{% static 'css/your-daisyui-build.css' %}">
<link rel="stylesheet" href="{% static 'css/daisy-cotton-ext.css' %}">
```

Yours first is the order to rely on. The other order is tested and works against a Tailwind 4 build.

## Classes you pass

A class you pass to a block through `class`, or write inside a slot, is yours and comes from your build. The stylesheet never supplies it.
