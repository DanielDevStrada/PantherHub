import pytest
import os
import django
from django.test import TestCase
from django.urls import reverse


os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.resource import Resource
from ResourceFinder.models.survey import Survey
from ResourceFinder.models.department import Department


@pytest.mark.django_db
def test_homepage_and_styling(client):
    url = reverse("index")
    response = client.get(url)

    assert (
        response.status_code == 200
    ), f"Expected status code 200, but got {response.status_code}"
    assert (
        b"<title>UWM PantherHub</title>" in response.content
    ), "Title tag '<title>UWM PantherHub</title>' not found in response content"
    assert "homepage.html" in [
        template.name for template in response.templates
    ], "'homepage.html' template was not used in the response"
    assert (
        b'<link rel="stylesheet" href="/static/homepage.css"' in response.content
    ), "Stylesheet link '/static/homepage.css' not found in response content"
    assert (
        b'<script type="module" src="/static/pages/homepage.js"></script>'
        in response.content
    ), "Script tag '/static/pages/homepage.js' not found in response content"


@pytest.mark.django_db
def test_homepage_contains_dynamic_content(client):
    url = reverse("index")

    department = Department.objects.create(departmentName="Library")
    Resource.objects.create(resourceName="Books", department=department)
    Survey.objects.create(surveyID="1")

    client.login(username="aranvsaxena", password="arnav")

    response = client.get(url)

    assert (
        b"Library" in response.content
    ), "Expected 'Library' to be in the page content, but it was not found."
    assert (
        b"Books" in response.content
    ), "Expected 'Books' to be in the page content, but it was not found."
    assert (
        b"Survey 1" in response.content
    ), "Expected 'Survey 1' to be in the page content, but it was not found."


@pytest.mark.django_db
def test_homepage_links(client):
    department = Department.objects.create(departmentName="Library")
    resource = Resource.objects.create(resourceName="Books", department=department)
    survey = Survey.objects.create(surveyID="1")

    url = reverse("index")
    response = client.get(url)

    assert (
        reverse("index") in response.content.decode()
    ), "The homepage link was not found in the page content."

    resource_url = reverse("resources_detail", args=[resource.pk])
    survey_url = reverse("surveys_detail", args=[survey.pk])

    assert (
        resource_url in response.content.decode()
    ), f"Resource link '{resource_url}' was not found in the page content."
    assert (
        survey_url in response.content.decode()
    ), f"Survey link '{survey_url}' was not found in the page content."
