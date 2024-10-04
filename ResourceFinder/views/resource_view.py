from django.views import View
from django.shortcuts import render, get_object_or_404


from ResourceFinder.models.resource import Resource


#pragma: no cover
class ResourceView(View):
    template_name = 'resources.html'

    def get(self, request, pk=None):
        if pk is not None:
            return self.get_single_resource(request, pk)
        else:
            return self.get_all_resources(request)

    def get_all_resources(self, request):
        resources = Resource.objects.all()
        return render(request, self.template_name, {'resources': resources})

    def get_single_resource(self, request, pk):
        resource = get_object_or_404(Resource, pk=pk)
        return render(request, self.template_name, {'resource': resource})