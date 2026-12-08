"""Views for the profiles app."""

import time

import sentry_sdk
from django.http import Http404
from django.shortcuts import render

from profiles.models import Profile


def index(request):
    """Render the profiles index page and emit Sentry metrics.

    Emits the following Sentry metrics on each request:
    - ``profiles.index.views`` (counter): page view count.
    - ``profiles.total_count`` (gauge): current number of profiles in the database.
    - ``profiles.index.query_time`` (distribution): time spent fetching profiles from the database.
    - ``profiles.index.response_time`` (distribution): total view processing time.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :return: The rendered index page with all profiles.
    :rtype: django.http.HttpResponse
    """
    start = time.perf_counter()

    # Counter: increment the page view count.
    sentry_sdk.metrics.count(
        "profiles.index.views",
        1,
        attributes={
            "page": "profiles_index",
            "method": request.method,
        },
    )

    # Gauge: snapshot the current total number of profiles.
    sentry_sdk.metrics.gauge(
        "profiles.total_count",
        Profile.objects.count(),
        attributes={"page": "profiles_index"},
    )

    profiles_list = Profile.objects.all()
    query_ms = (time.perf_counter() - start) * 1000

    # Distribution: record the database query duration (percentiles available).
    sentry_sdk.metrics.distribution(
        "profiles.index.query_time",
        query_ms,
        unit="millisecond",
        attributes={"page": "profiles_index"},
    )

    context = {"profiles_list": profiles_list}
    response = render(request, "profiles/index.html", context)
    elapsed_ms = (time.perf_counter() - start) * 1000

    # Distribution: record the total view processing time.
    sentry_sdk.metrics.distribution(
        "profiles.index.response_time",
        elapsed_ms,
        unit="millisecond",
        attributes={
            "page": "profiles_index",
            "nb_profiles": len(profiles_list),
        },
    )

    return response


def profile(request, username):
    """Render the detail page of a single profile and log the visit to Sentry.

    Sends a Sentry event (``capture_message``) with the profile username
    and requested URL as extra context.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :param username: The username of the profile to display.
    :type username: str
    :return: The rendered profile page.
    :rtype: django.http.HttpResponse
    """
    try:
        profile = Profile.objects.get(user__username=username)
    except Profile.DoesNotExist:
        sentry_sdk.capture_exception(
            extras={"username": username, "url": request.path}
        )
        raise Http404(f"Profile '{username}' not found")
    context = {"profile": profile}

    # Log a custom Sentry event for analytics/alerting on detail page visits.
    sentry_sdk.capture_message(
        "Profile detail page visited",
        level="info",
        extras={
            "username": username,
            "favorite_city": profile.favorite_city,
            "url": request.path,
        },
    )
    return render(request, "profiles/profile.html", context)
