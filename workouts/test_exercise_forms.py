from django.test import TestCase
from django.urls import reverse

from .models import Exercise


class ExerciseFormTests(TestCase):
    def test_create_list_update_delete(self):
        listing = reverse("workouts:exercise_list")
        data = {"name": "Присед", "muscle_group": "legs"}
        response = self.client.post(reverse("workouts:exercise_add"), data)
        self.assertRedirects(response, listing)
        exercise = Exercise.objects.get()
        self.assertContains(self.client.get(listing), exercise.name)
        edit = reverse("workouts:exercise_edit", args=[exercise.pk])
        data["name"] = "Присед со штангой"
        self.assertRedirects(self.client.post(edit, data), listing)
        exercise.refresh_from_db()
        self.assertEqual(exercise.name, data["name"])
        delete = reverse("workouts:exercise_delete", args=[exercise.pk])
        self.assertContains(self.client.get(delete), exercise.name)
        self.assertRedirects(self.client.post(delete), listing)
        self.assertFalse(Exercise.objects.exists())

    def test_missing_name(self):
        response = self.client.post(reverse("workouts:exercise_add"), {"muscle_group": "legs"})
        self.assertIn("name", response.context["form"].errors)
        self.assertFalse(Exercise.objects.exists())
