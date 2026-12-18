from django import template


register = template.Library()


@register.simple_tag(takes_context=True)
def is_active_url(context, url_name, namespace=None):
    match = context["request"].resolver_match
    if not match:
        return False
    if namespace and match.namespace != namespace:
        return False
    return match.url_name == url_name


@register.simple_tag(takes_context=True)
def is_active_app(context, app_name):
    match = context["request"].resolver_match
    if not match:
        return False
    return match.app_name == app_name