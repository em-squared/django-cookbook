import json

from django.test import TestCase, override_settings

from apps.core.models import ExampleModel


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class IndexViewTests(TestCase):
    def test_index_uses_single_tailwind_build_not_precompiled_kit_css(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn("/static/css/tailwind.css", content)
        self.assertNotIn("django_cotton_ui/cotton-ui.css", content)


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class ExampleCreateViewTests(TestCase):
    def test_get_full_page_includes_layout(self):
        response = self.client.get("/examples/new/")
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('id="main-content"', content)
        self.assertIn('name="name"', content)
        self.assertIn('name="description"', content)
        self.assertNotIn('hx-post', content)

    def test_get_htmx_returns_form_fragment_without_main_layout(self):
        response = self.client.get(
            "/examples/new/",
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('name="name"', content)
        self.assertNotIn('id="main-content"', content)
        self.assertIn('hx-post', content)

    def test_post_valid_htmx_returns_no_content_and_trigger(self):
        response = self.client.post(
            "/examples/new/",
            {"name": "Test Example", "description": "A description"},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 204)
        triggers = json.loads(response["HX-Trigger"])
        self.assertIn("examplesChanged", triggers)

    def test_post_valid_browser_redirects_home(self):
        response = self.client.post(
            "/examples/new/",
            {"name": "Browser Example", "description": "Created from browser"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/")

    def test_post_invalid_htmx_rerenders_form_with_errors(self):
        response = self.client.post(
            "/examples/new/",
            {"name": "", "description": ""},
            HTTP_HX_REQUEST="true",
        )
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('name="name"', content)
        self.assertIn("aria-invalid", content)


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class ExampleUpdateViewTests(TestCase):
    def setUp(self):
        self.example = ExampleModel.objects.create(
            name='Original name',
            description='Original description',
        )
        self.edit_url = f'/examples/{self.example.pk}/edit/'

    def test_get_full_page_includes_layout_and_prefilled_values(self):
        response = self.client.get(self.edit_url)
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('id="main-content"', content)
        self.assertIn('Original name', content)
        self.assertIn('Original description', content)
        self.assertNotIn('hx-post', content)

    def test_get_unknown_id_redirects_home(self):
        response = self.client.get('/examples/99999/edit/')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/')

    def test_get_htmx_returns_form_with_update_post_target(self):
        response = self.client.get(
            self.edit_url,
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn(f'hx-post="{self.edit_url}"', content)
        self.assertNotIn('id="main-content"', content)

    def test_get_htmx_unknown_id_returns_404(self):
        response = self.client.get(
            '/examples/99999/edit/',
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 404)

    def test_post_valid_htmx_returns_no_content_and_trigger(self):
        response = self.client.post(
            self.edit_url,
            {'name': 'Updated name', 'description': 'Updated description'},
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 204)
        triggers = json.loads(response['HX-Trigger'])
        self.assertIn('examplesChanged', triggers)
        self.example.refresh_from_db()
        self.assertEqual(self.example.name, 'Updated name')

    def test_post_valid_browser_redirects_home_and_updates_model(self):
        response = self.client.post(
            self.edit_url,
            {'name': 'Browser updated', 'description': 'Browser description'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/')
        self.example.refresh_from_db()
        self.assertEqual(self.example.name, 'Browser updated')

    def test_post_invalid_htmx_rerenders_form_with_errors(self):
        response = self.client.post(
            self.edit_url,
            {'name': '', 'description': ''},
            HTTP_HX_REQUEST='true',
        )
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('aria-invalid', content)