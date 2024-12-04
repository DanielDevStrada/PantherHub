from django.forms import ModelForm
from django import forms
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
        widgets = {
            "resourceDescription": forms.Textarea(
                attrs={"placeholder": "Enter a description of the resource"}
            ),
            "resourceFile": forms.FileInput(),
        }
