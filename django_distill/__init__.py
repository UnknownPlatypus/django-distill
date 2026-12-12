from functools import partial

from django.urls.resolvers import RegexPattern, RoutePattern

from django_distill.apps import _distilled_path
from django_distill.urls import (
    add_distilled_url,
    get_distilled_url_by_name,
    get_distilled_urls,
)

__all__ = [
    "add_distilled_url",
    "distill_path",
    "distill_re_path",
    "get_distilled_url_by_name",
    "get_distilled_urls",
    "urls_to_distill",
]
__version__ = "4.0.6"


# Populated by django_distill.apps.DistillConfig.ready()
urls_to_distill = []

distill_path = partial(_distilled_path, distill_path=True, Pattern=RoutePattern)
distill_re_path = partial(_distilled_path, distill_path=True, Pattern=RegexPattern)
