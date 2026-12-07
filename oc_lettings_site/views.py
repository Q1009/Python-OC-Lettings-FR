"""Views for the OC Lettings site."""

from django.shortcuts import render


def index(request):
    """Render the site home page.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :return: The rendered home page.
    :rtype: django.http.HttpResponse
    """
    return render(request, "index.html")


def trigger_error(request):
    """."""
    1 / 0
