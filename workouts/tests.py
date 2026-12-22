from django.test import SimpleTestCase
from django.urls import reverse


class IndexTests(SimpleTestCase):
    def test_homepage_renders(self):
        url = reverse("workouts:index")
        self.assertEqual(url, "/")

        response = self.client.get(url)

        self.assertContains(response, "<h1>Дневник тренировок</h1>", html=True)
        self.assertTemplateUsed(response, "workouts/index.html")
