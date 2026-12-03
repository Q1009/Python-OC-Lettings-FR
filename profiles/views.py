"""Views for the profiles app."""

from django.shortcuts import render

from profiles.models import Profile


def index(request):
    """Render the profiles index page.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :return: The rendered index page with all profiles.
    :rtype: django.http.HttpResponse
    """
    profiles_list = Profile.objects.all()
    context = {"profiles_list": profiles_list}
    return render(request, "profiles/index.html", context)


def profile(request, username):
    """Render the detail page of a single profile.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :param username: The username of the profile to display.
    :type username: str
    :return: The rendered profile page.
    :rtype: django.http.HttpResponse
    """
    profile = Profile.objects.get(user__username=username)
    context = {"profile": profile}
    return render(request, "profiles/profile.html", context)
