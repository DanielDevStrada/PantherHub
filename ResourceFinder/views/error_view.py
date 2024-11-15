# views.py

from django.shortcuts import render


def custom_page_not_found_view(request, exception=None):
    return render(request, '404_error.html', status=404)
