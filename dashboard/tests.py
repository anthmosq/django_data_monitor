from django.test import SimpleTestCase


class DashboardRootViewTests(SimpleTestCase):
    def test_root_url_returns_200(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
