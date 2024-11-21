from django.forms import ModelForm
from ResourceFinder.models.resource import Resource


class ResourceModelForm(ModelForm):
    class Meta:
        model = Resource
        fields = [
            "resourceID",
            "resourceName",
            "department",
            "resourcePhone",
            "resourceAddress",
            "resourceDescription",
            "resourceFile",
        ]
