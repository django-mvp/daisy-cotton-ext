# Use it with daisy-cotton and django-mvp

daisy-cotton-ext sits on top of two other packages, and a tag can come from any of them. This page says which, and what to do when two ship the same name.

## Know which package a tag comes from

- **daisy-cotton** has one component for each daisyUI component: `<c-button>`, `<c-card>`, `<c-form.input>`. The blocks here use them, so they must be installed, and pip installs them with this package. Nothing here replaces them.
- **daisy-cotton-ext** has the blocks: `<c-hero.centred>`, `<c-section>`, `<c-quote.card>`.
- **[django-mvp](https://github.com/django-mvp/django-mvp)** is an optional host. It supplies daisyUI and a Tailwind build, so a project that uses it satisfies this package's daisyUI requirement.

`python manage.py cotton_components --show section` prints, for any tag, the package that renders it and the packages whose copies it hides.

## Keep the apps in order

Django uses the first template it finds, in `INSTALLED_APPS` order, so a name two apps ship goes to whichever is listed first. django-mvp keeps the components it owns under `<c-mvp.…>`, and its few unprefixed ones (`app`, `bottom_sheet`, `card`, `icon`, `modal`, `nav_picker`, `title` and `toolbar`) share no name with this package's blocks, so the order between `daisy_cotton_ext` and `mvp` changes nothing for them. A project's own component at the same path as one of these blocks wins over it when the project's templates come first, which is how you replace a block.
