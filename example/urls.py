"""URL routes for the example project."""

from functools import wraps

from django.conf import settings
from django.http import Http404
from django.urls import URLPattern, include, path
from django_cotton_gallery import urls as gallery_urls

from example.views import ComponentView, HomeView, PreviewView


def development_only(view):
    """Wrap a view so it answers 404 unless DEBUG is on when the request arrives.

    Args:
        view: The view to wrap.

    Returns:
        The wrapped view.
    """

    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not settings.DEBUG:
            raise Http404
        return view(request, *args, **kwargs)

    return wrapped


# The gallery serves the source of every component it indexes, so it answers only
# under DEBUG. Checked per request, not when this module is imported: the sidebar
# links the gallery on the same check, and the two would disagree whenever DEBUG
# changed in between, as the test runner does before the first request.
gallery_patterns = [
    URLPattern(
        pattern.pattern,
        development_only(pattern.callback),
        pattern.default_args,
        pattern.name,
    )
    for pattern in gallery_urls.urlpatterns
]

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path(
        "components/<slug:family>/<slug:component>/",
        ComponentView.as_view(),
        name="component",
    ),
    path(
        "components/<slug:family>/<slug:component>/preview/",
        PreviewView.as_view(),
        name="preview",
    ),
    path("__reload__/", include("django_browser_reload.urls")),
    path("", include((gallery_patterns, gallery_urls.app_name))),
]

# Django reads these only from the module named by ROOT_URLCONF.
handler400 = "mvp.views.bad_request"
handler403 = "mvp.views.permission_denied"
handler404 = "mvp.views.not_found"
handler500 = "mvp.views.server_error"
