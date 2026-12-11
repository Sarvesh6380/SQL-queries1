import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTING_MODULE','1st.py')

app =get_wsgi_applicatoin()
