from django.http import HttpRequest
from django.test import TestCase
from lists.views import home_page

# Create your tests here.
class SmokeTest(TestCase):
    def test_home_page_returns_correct_html(self):
        request = HttpRequest()
        response = home_page(request)
        html = response.content.decode("utf8")
        self.assertIn("To-Do", html)
        self.assertTrue(html.startswith("<!DOCTYPE html>"))
        self.assertTrue(html.endswith("</html>"))