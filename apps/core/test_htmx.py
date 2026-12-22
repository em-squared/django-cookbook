import json
from unittest.mock import patch

from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase

from apps.core.htmx import (
    htmx_no_content,
    is_htmx,
    render_dual,
    trigger_client_event,
)


class HtmxHelperTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_is_htmx_false_without_header(self):
        request = self.factory.get('/')
        self.assertFalse(is_htmx(request))

    def test_is_htmx_true_with_header(self):
        request = self.factory.get('/', HTTP_HX_REQUEST='true')
        self.assertTrue(is_htmx(request))

    def test_trigger_client_event_sets_json_header(self):
        response = HttpResponse()
        trigger_client_event(response, 'examplesChanged')
        triggers = json.loads(response['HX-Trigger'])
        self.assertIn('examplesChanged', triggers)

    def test_htmx_no_content_returns_204_with_trigger(self):
        response = htmx_no_content('examplesChanged')
        self.assertEqual(response.status_code, 204)
        triggers = json.loads(response['HX-Trigger'])
        self.assertIn('examplesChanged', triggers)

    @patch('apps.core.htmx.render')
    def test_render_dual_uses_fragment_for_htmx(self, mock_render):
        mock_render.side_effect = lambda _req, template_name, _ctx, status=200: HttpResponse(
            template_name,
            status=status,
        )
        request = self.factory.get('/examples/new/', HTTP_HX_REQUEST='true')
        response = render_dual(
            request,
            page_template='core/example_form.html',
            fragment_template='components/core/example_form.html',
            context={},
        )
        self.assertEqual(response.content.decode(), 'components/core/example_form.html')