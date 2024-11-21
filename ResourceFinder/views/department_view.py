from django.http import JsonResponse
from django.views import View, generic
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db import IntegrityError
from ResourceFinder.models.department import Department
from ResourceFinder.forms.departmentForm import DepartmentModelForm


class DepartmentListView(View):
    template_name = "departments_all.html"

    def get(self, request):
        departments = Department.objects.all()
        return render(request, self.template_name, {"departments": departments})


class DepartmentCreateView(View):
    template_name = "departments_create.html"

    def get(self, request):
        form = DepartmentModelForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = DepartmentModelForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect("departments_all")
            except IntegrityError:
                form.add_error(
                    None, "A department with this information already exists."
                )
        return render(request, self.template_name, {"form": form})


class DepartmentUpdateView(generic.edit.UpdateView):
    model = Department
    form_class = DepartmentModelForm
    template_name = "departments_edit.html"
    success_url = reverse_lazy("departments_all")


class DepartmentDeleteView(generic.edit.DeleteView):
    model = Department
    template_name = "departments_delete.html"
    success_url = reverse_lazy("departments_all")
