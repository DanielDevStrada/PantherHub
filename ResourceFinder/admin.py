from django.contrib import admin
from .models.survey import Survey
from .models.resource import Resource

admin.site.register(Survey)
admin.site.register(Resource)