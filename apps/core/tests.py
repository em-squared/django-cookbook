from django.test import SimpleTestCase, override_settings


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class IndexViewTests(SimpleTestCase):
    def test_index_uses_single_tailwind_build_not_precompiled_kit_css(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn("/static/css/tailwind.css", content)
        self.assertNotIn("django_cotton_ui/cotton-ui.css", content)