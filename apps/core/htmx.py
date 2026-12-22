from __future__ import annotations

import json
from typing import Any

from django.core.serializers.json import DjangoJSONEncoder
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render


def is_htmx(request: HttpRequest) -> bool:
    """Return True when the request was issued by HTMX (HX-Request header)."""
    return request.headers.get('HX-Request') == 'true'


def trigger_client_event(
    response: HttpResponse,
    name: str,
    detail: Any = None,
) -> HttpResponse:
    """Set or merge an HX-Trigger client event on an HTTP response."""
    trigger_value: Any = detail if detail is not None else None
    new_event: dict[str, Any] = {name: trigger_value}

    existing = response.get('HX-Trigger')
    if existing:
        merged = json.loads(existing)
        if not isinstance(merged, dict):
            merged = {existing: None}
        merged.update(new_event)
        response['HX-Trigger'] = json.dumps(merged, cls=DjangoJSONEncoder)
    else:
        response['HX-Trigger'] = json.dumps(new_event, cls=DjangoJSONEncoder)

    return response


def htmx_no_content(*event_names: str) -> HttpResponse:
    """Return 204 No Content with one or more HX-Trigger client events."""
    response = HttpResponse(status=204)
    response['HX-Reswap'] = 'none'
    for name in event_names:
        trigger_client_event(response, name)
    return response


def render_dual(
    request: HttpRequest,
    *,
    page_template: str,
    fragment_template: str,
    context: dict[str, Any] | None = None,
    status: int = 200,
) -> HttpResponse:
    """Render a full page or an HTMX fragment from the same context."""
    template_name = fragment_template if is_htmx(request) else page_template
    return render(request, template_name, context or {}, status=status)


def htmx_or_redirect(
    request: HttpRequest,
    *,
    redirect_to: str,
    htmx_response: HttpResponse,
) -> HttpResponse:
    """Return an HTMX-specific response or redirect for full-page navigation."""
    if is_htmx(request):
        return htmx_response
    return redirect(redirect_to)