# views.py

from django.shortcuts import render


def custom_page_not_found_view(request, _exception):
    return render(request, '404_error.html', status=404)
