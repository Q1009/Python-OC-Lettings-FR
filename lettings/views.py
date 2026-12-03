"""Views for the lettings app."""

from django.shortcuts import render

from lettings.models import Letting


def index(request):
    """Render the lettings index page.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :return: The rendered index page with all lettings.
    :rtype: django.http.HttpResponse
    """
    lettings_list = Letting.objects.all()
    context = {"lettings_list": lettings_list}
    return render(request, "lettings/index.html", context)


def letting(request, letting_id):
    """Render the detail page of a single letting.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :param letting_id: The primary key of the letting to display.
    :type letting_id: int
    :return: The rendered letting page with its title and address.
    :rtype: django.http.HttpResponse
    """
    letting = Letting.objects.get(id=letting_id)
    context = {
        "title": letting.title,
        "address": letting.address,
    }
    return render(request, "lettings/letting.html", context)
