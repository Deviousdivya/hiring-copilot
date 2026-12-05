"""Vercel serverless entrypoint. Migrates and seeds the (ephemeral) demo database on cold start."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from django.core.management import call_command  # noqa: E402
from django.core.wsgi import get_wsgi_application  # noqa: E402

app = get_wsgi_application()

if os.environ.get("VERCEL"):
    call_command("migrate", interactive=False, verbosity=0)
    from django.conf import settings  # noqa: E402

    if settings.AUTO_SEED:
        from recruit.seed import seed  # noqa: E402

        seed()
