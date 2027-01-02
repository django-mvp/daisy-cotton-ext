# Points

A short list of reasons, each a mark, a few words in bold and a sentence. `<c-points>` is the list and `<c-points.point>` is one reason in it.

```html
<c-points>
  <c-points.point title="Ten minutes to set up.">
    Connect a repository and your next deploy shows up on its own.
  </c-points.point>
  <c-points.point title="Works where you already deploy from.">
    <c-slot name="mark"><c-icon name="github" /></c-slot>
    GitHub, GitLab and Bitbucket.
  </c-points.point>
</c-points>
```

The mark is a tick in the theme's primary colour unless the `mark` slot holds something else. Either way it is hidden from a screen reader, so the words have to carry the point alone.
