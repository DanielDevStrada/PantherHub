from django.http import HttpResponse, JsonResponse
from django.views import View
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models.functions import Lower


from ResourceFinder.models.resource import Resource
from ResourceFinder.forms.resourceForm import ResourceModelForm


class ResourceView(View):
    template_name = "resources.html"

    def get(self, request, pk):
        resource = get_object_or_404(Resource, pk=pk)

        other_resources = Resource.objects.exclude(pk=pk)
        suggested_resources = other_resources.filter(department=resource.department)[:2]

        return render(
            request,
            self.template_name,
            {"resource": resource, "suggestions": suggested_resources},
        )


class ResourceUpdateView(View):
    template_name = "resource_edit.html"

    def get(self, request, pk):
        resource_model = get_object_or_404(Resource, pk=pk)
        resource_form = ResourceModelForm(instance=resource_model)
        return render(request, self.template_name, {"resource_form": resource_form, "resource": resource_model})

    def post(self, request, pk):
        resource_model = get_object_or_404(Resource, pk=pk)
        resource_form = ResourceModelForm(
            request.POST, request.FILES, instance=resource_model
        )

        if resource_form.is_valid():
            resource_form.save()
            return redirect("resources_detail", pk=pk)
        else:
            return render(request, self.template_name, {"resource_form": resource_form, "resource": resource_model})


class ResourceCreateView(View):
    template_name = "resource_create.html"

    def get(self, request):
        resource = ResourceModelForm()
        return render(request, self.template_name, {"resource_form": resource})

    def post(self, request):
        resource = ResourceModelForm(request.POST, request.FILES)

        if resource.is_valid():
            resource = resource.save()
            return redirect("resources_detail", resource.pk)
        else:
            return render(request, self.template_name, {"resource_form": resource})


class ResourceDeleteView(View):
    template_name = "resource_delete.html"

    def get(self, request, pk):
        resource = get_object_or_404(Resource, pk=pk)
        return render(request, self.template_name, {"resource": resource})

    def post(self, request, pk):
        resource = get_object_or_404(Resource, pk=pk)
        resource.delete()
        return redirect("resources_all")


class AllResourcesView(View):
    template_name = "resources_all.html"

    def get(self, request):
        resources = Resource.objects.all().order_by(Lower("resourceName"))
        return render(request, self.template_name, {"resources": resources})

    def post(self, request):
        form = ResourceModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("resources_all")
        return render(request, "resources_create.html", {"form": form})
