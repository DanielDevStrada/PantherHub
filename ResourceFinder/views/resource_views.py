from django.views import View
from django.shortcuts import render
from ResourceFinder.models.resource import *

class ResourceView(View):
    template_name = 'resource.html'

    def get(self, request, pk):
        resource = Resource.objects.get(pk=pk) # get the resource by its private key
        return render(request, self.template_name, {'resource': resource})
        # resource is sent alongside the request, and the template name as context which can be used on the template