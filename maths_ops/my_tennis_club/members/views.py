from django.http import HttpResponse
from django.template import loader
from django.utils.translation import template

def members(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render())