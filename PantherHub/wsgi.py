"""
WSGI config for PantherHub project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.0/howto/deployment/wsgi/
"""

import os
import sys
from pathlib import Path


# Add the project directory to the sys.path
project_home = str(Path(__file__).resolve().parent)
if project_home not in sys.path:
    sys.path.append(project_home)

# Activate the virtual environment created by Poetry
activate_this = os.path.expanduser('~/.cache/pypoetry/virtualenvs/PantherHub/bin/activate_this.py')
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

# Set the DJANGO_SETTINGS_MODULE environment variable
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "PantherHub.settings")

# Import Django and start the application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
