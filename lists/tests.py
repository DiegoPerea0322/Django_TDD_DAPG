from django.http import HttpRequest
from django.test import TestCase
from lists.views import home_page

# Create your tests here.
class SmokeTest(TestCase):
    def test_home_page_returns_correct_html(self):
        response = self.client.get("/")
        self.assertContains(response, "<title>To-Do lists</title>")
        self.assertContains(response, "<!DOCTYPE html>")
        self.assertContains(response, "</html>")
