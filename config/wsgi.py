# +++++++++++ DJANGO +++++++++++
# To use your own Django app use code like this:
import os
import sys
import site

# add project root (folder that contains manage.py)
project_home = '/home/moeb99/german_vocab_trainer'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Add any virtualenv site-packages from ~/.virtualenvs (PythonAnywhere common setup)
venv_base = os.path.expanduser('~/.virtualenvs')
pyver = f'python{sys.version_info.major}.{sys.version_info.minor}'
if os.path.isdir(venv_base):
    for v in os.listdir(venv_base):
        site_packages = os.path.join(venv_base, v, 'lib', pyver, 'site-packages')
        if os.path.isdir(site_packages):
            site.addsitedir(site_packages)

# point to your Django settings module (adjust if your settings module lives elsewhere)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()