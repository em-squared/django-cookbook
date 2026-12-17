from django.conf import settings

def global_context(request):
    return {
        'site_title': settings.GLOBAL_VARS['site_title'],
        'LANGUAGE_COUNTRY_CODES': settings.LANGUAGE_COUNTRY_CODES,
    }