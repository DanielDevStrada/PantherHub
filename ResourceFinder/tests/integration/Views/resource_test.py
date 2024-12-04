import pytest
import os
import django
from django.urls import reverse


os.environ["DJANGO_SETTINGS_MODULE"] = "PantherHub.settings"
django.setup()
from ResourceFinder.models.resource import Resource


@pytest.mark.django_db
def test_resource_detail_and_styling(client):
    # Create a sample resource object
    resource = Resource.objects.create(
        resourceName="Sample Resource",
        resourceAddress="Sample Address",
        resourcePhone="123-456-7890",
        resourceDescription="This is a sample description.",
    )

    # Get the URL for the resource detail view
    url = reverse("resources_detail", args=[resource.pk])
    response = client.get(url)

    assert (
        response.status_code == 200
    ), f"Expected status code 200, but got {response.status_code}"
    assert (
        f"<title>{resource.resourceName}</title>" in response.content.decode()
    ), f"Title tag '<title>{resource.resourceName}</title>' not found in response content"
    assert "resources.html" in [
        template.name for template in response.templates
    ], "'resources.html' template was not used in the response"
    assert (
        '<link rel="stylesheet" href="/static/resources.css"'
        in response.content.decode()
    ), "Stylesheet link '/static/resources.css' not found in response content"


@pytest.mark.django_db
def test_resource_detail_contains_dynamic_content(client):
    # Create a sample resource
    resource = Resource.objects.create(
        resourceName="Sample Resource",
        resourceAddress="Sample Address",
        resourcePhone="123-456-7890",
        resourceDescription="This is a sample description.",
    )

    # Assume suggestions are other resources for simplicity
    suggestion1 = Resource.objects.create(
        resourceName="Suggestion 1",
        resourceAddress="Address 1",
        resourcePhone="111-111-1111",
        resourceDescription="Description 1",
    )
    suggestion2 = Resource.objects.create(
        resourceName="Suggestion 2",
        resourceAddress="Address 2",
        resourcePhone="222-222-2222",
        resourceDescription="Description 2",
    )

    # Get the URL for the resource detail view
    url = reverse("resources_detail", args=[resource.pk])
    response = client.get(url)

    assert (
        resource.resourceName in response.content.decode()
    ), f"Expected '{resource.resourceName}' to be in the page content, but it was not found."
    assert (
        resource.resourceAddress in response.content.decode()
    ), f"Expected '{resource.resourceAddress}' to be in the page content, but it was not found."
    assert (
        resource.resourcePhone in response.content.decode()
    ), f"Expected '{resource.resourcePhone}' to be in the page content, but it was not found."
    assert (
        resource.resourceDescription in response.content.decode()
    ), f"Expected '{resource.resourceDescription}' to be in the page content, but it was not found."
    assert (
        suggestion1.resourceName in response.content.decode()
    ), f"Expected suggestion '{suggestion1.resourceName}' to be in the page content, but it was not found."
    assert (
        suggestion2.resourceName in response.content.decode()
    ), f"Expected suggestion '{suggestion2.resourceName}' to be in the page content, but it was not found."


@pytest.mark.django_db
def test_resource_detail_links(client):
    # Create a sample resource
    resource = Resource.objects.create(
        resourceName="Sample Resource",
        resourceAddress="Sample Address",
        resourcePhone="123-456-7890",
        resourceDescription="This is a sample description.",
    )

    # Get the URL for the resource detail view
    url = reverse("resources_detail", args=[resource.pk])
    response = client.get(url)

    edit_url = reverse("resources_edit", args=[resource.pk])
    delete_url = reverse("resources_delete", args=[resource.pk])

    assert (
        edit_url in response.content.decode()
    ), f"Edit link '{edit_url}' was not found in the page content."
    assert (
        delete_url in response.content.decode()
    ), f"Delete link '{delete_url}' was not found in the page content."
