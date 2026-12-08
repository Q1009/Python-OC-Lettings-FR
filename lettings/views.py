"""Views for the lettings app."""

import time

import sentry_sdk
from django.http import Http404
from django.shortcuts import render

from lettings.models import Letting


def index(request):
    """Render the lettings index page and emit Sentry metrics.

    Emits the following Sentry metrics on each request:
    - ``lettings.index.views`` (counter): page view count.
    - ``lettings.total_count`` (gauge): current number of lettings in the database.
    - ``lettings.index.query_time`` (distribution): time spent fetching lettings from the database.
    - ``lettings.index.response_time`` (distribution): total view processing time.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :return: The rendered index page with all lettings.
    :rtype: django.http.HttpResponse
    """
    start = time.perf_counter()

    # Counter: increment the page view count.
    sentry_sdk.metrics.count(
        "lettings.index.views",
        1,
        attributes={
            "page": "lettings_index",
            "method": request.method,
        },
    )

    # Gauge: snapshot the current total number of lettings.
    sentry_sdk.metrics.gauge(
        "lettings.total_count",
        Letting.objects.count(),
        attributes={"page": "lettings_index"},
    )

    lettings_list = Letting.objects.all()
    query_ms = (time.perf_counter() - start) * 1000

    # Distribution: record the database query duration (percentiles available).
    sentry_sdk.metrics.distribution(
        "lettings.index.query_time",
        query_ms,
        unit="millisecond",
        attributes={"page": "lettings_index"},
    )

    context = {"lettings_list": lettings_list}
    response = render(request, "lettings/index.html", context)
    elapsed_ms = (time.perf_counter() - start) * 1000

    # Distribution: record the total view processing time.
    sentry_sdk.metrics.distribution(
        "lettings.index.response_time",
        elapsed_ms,
        unit="millisecond",
        attributes={
            "page": "lettings_index",
            "nb_lettings": len(lettings_list),
        },
    )

    return response


def letting(request, letting_id):
    """Render the detail page of a single letting and log the visit to Sentry.

    Sends a Sentry event (``capture_message``) with the letting ID, title,
    and requested URL as extra context.

    :param request: The HTTP request.
    :type request: django.http.HttpRequest
    :param letting_id: The primary key of the letting to display.
    :type letting_id: int
    :return: The rendered letting page with its title and address.
    :rtype: django.http.HttpResponse
    """
    try:
        letting = Letting.objects.get(id=letting_id)
    except Letting.DoesNotExist:
        sentry_sdk.capture_exception(
            extras={"letting_id": letting_id, "url": request.path}
        )
        raise Http404(f"Letting {letting_id} not found")
    context = {
        "title": letting.title,
        "address": letting.address,
    }

    # Log a custom Sentry event for analytics/alerting on detail page visits.
    sentry_sdk.capture_message(
        "Letting detail page visited",
        level="info",
        extras={
            "letting_id": letting_id,
            "letting_title": letting.title,
            "url": request.path,
        },
    )
    return render(request, "lettings/letting.html", context)
