"""
WSGI config for project project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os
# Source - https://stackoverflow.com/a/66622430
# Posted by XerxesCodes, modified by community. See post 'Timeline' for change history
# Retrieved 2026-10-29, License - CC BY-SA 4.0

#from django.conf import settings.

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

application = get_wsgi_application()
