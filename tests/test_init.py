import subprocess
import sys

from django.conf import settings
from django.test import SimpleTestCase


class DistillInitTestSuite(SimpleTestCase):
    def test_distill_path_works_before_apps_are_ready(self):
        # In a fresh interpreter, as for a URL module imported before Django loads the apps.
        code = (
            "from django_distill import distill_path, distill_re_path\n"
            "assert distill_path('page/', lambda r: None, name='page').is_distilled\n"
            "assert distill_re_path('^page/$', lambda r: None, name='page').is_distilled\n"
        )
        subprocess.run([sys.executable, "-c", code], cwd=settings.BASE_DIR, check=True)
