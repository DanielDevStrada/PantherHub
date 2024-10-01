from django.views import View
from django.shortcuts import render
from ResourceFinder.models.resource import *

class ResourceView(View):
    template_name = 'resource.html'

    def get(self, request, pk):
        resource = Resource.objects.get(pk=pk)
        return render(request, self.template_name, {'resource': resource})