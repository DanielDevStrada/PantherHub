from django.forms import ModelForm
from ResourceFinder.models.department import Department


class DepartmentModelForm(ModelForm):
    class Meta:
        model = Department
        fields = [
            "departmentID",
            "departmentName",
            "departmentPhone",
            "departmentAddress",
            "departmentHead",
        ]
