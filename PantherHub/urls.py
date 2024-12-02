"""
URL configuration for PantherHub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from ResourceFinder.views import ResourceView, SurveyView, HomePageView, QuestionView
from ResourceFinder.views.question_view import (
    QuestionEditView,
    QuestionCreateView,
    QuestionDeleteView,
)
from ResourceFinder.views.resource_view import (
    ResourceUpdateView,
    ResourceDeleteView,
    ResourceCreateView,
    AllResourcesView,
)
from ResourceFinder.views.survey_view import (
    AllSurveysView,
    SurveyCreateView,
    SurveyDeleteView,
    SurveyEditView,
)
from ResourceFinder.views.department_view import (
    DepartmentCreateView,
    DepartmentEditView,
    DepartmentDeleteView,
    DepartmentListView,
)
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomePageView.as_view(), name="index"),
    path(
        "departments/all/",
        DepartmentListView.as_view(template_name="departments_all.html"),
        name="departments_all",
    ),
    path(
        "departments/create/", DepartmentCreateView.as_view(), name="departments_create"
    ),
    path(
        "departments/edit/<int:pk>/",
        DepartmentEditView.as_view(),
        name="departments_edit",
    ),
    path(
        "departments/delete/<int:pk>/",
        DepartmentDeleteView.as_view(),
        name="departments_delete",
    ),
    path(
        "resources/all/",
        AllResourcesView.as_view(template_name="resources_all.html"),
        name="resources_all",
    ),
    path("resources/", ResourceView.as_view(), name="resources"),
    path(
        "resources/<int:pk>/",
        ResourceView.as_view(template_name="resources.html"),
        name="resources_detail",
    ),
    path(
        "resources/edit/<int:pk>/",
        ResourceUpdateView.as_view(template_name="resources_edit.html"),
        name="resources_edit",
    ),
    path(
        "resources/delete/<int:pk>/",
        ResourceDeleteView.as_view(template_name="resources_delete.html"),
        name="resources_delete",
    ),
    path(
        "resources/create/",
        ResourceCreateView.as_view(template_name="resources_create.html"),
        name="resources_create",
    ),
    path(
        "surveys/all/",
        AllSurveysView.as_view(template_name="surveys_all.html"),
        name="surveys_all",
    ),
    path("surveys/", SurveyView.as_view(), name="surveys"),
    path(
        "surveys/<int:pk>/",
        SurveyView.as_view(template_name="surveys.html"),
        name="survey_detail",
    ),
    path(
        "surveys/create/",
        SurveyCreateView.as_view(template_name="surveys_create.html"),
        name="surveys_create",
    ),
    path(
        "surveys/edit/<int:pk>/",
        SurveyEditView.as_view(template_name="surveys_edit.html"),
        name="surveys_edit",
    ),
    path(
        "surveys/delete/<int:pk>/",
        SurveyDeleteView.as_view(template_name="surveys_delete.html"),
        name="surveys_delete",
    ),
    path(
        "questions/all/",
        QuestionView.as_view(template_name="questions_all.html"),
        name="questions_all",
    ),
    path(
        "questions/create/",
        QuestionCreateView.as_view(template_name="questions_create.html"),
        name="questions_create",
    ),
    path(
        "questions/edit/<int:pk>/",
        QuestionEditView.as_view(template_name="questions_edit.html"),
        name="questions_edit",
    ),
    path(
        "questions/delete/<int:pk>/",
        QuestionDeleteView.as_view(template_name="questions_delete.html"),
        name="questions_delete",
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
