from rest_framework import status
from rest_framework.test import APITestCase

from .models import Workout


class WorkoutAPITests(APITestCase):
    url = "/api/workouts/"

    def setUp(self):
        self.data = {"date": "2026-12-10", "title": "Ноги", "duration": 45, "note": "Присед"}
        self.workout = Workout.objects.create(**self.data)
        self.detail = f"{self.url}{self.workout.pk}/"

    def test_list_newest_first(self):
        newer = Workout.objects.create(date="2026-12-11", title="Спина")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([item["id"] for item in response.data], [newer.pk, self.workout.pk])

    def test_retrieve(self):
        response = self.client.get(self.detail)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"id": self.workout.pk, **self.data})

    def test_create_without_optional_fields(self):
        data = {"date": "2026-12-12", "title": "Верх"}
        response = self.client.post(self.url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        workout = Workout.objects.get(pk=response.data["id"])
        self.assertEqual(workout.title, data["title"])
        self.assertIsNone(workout.duration)
        self.assertEqual(workout.note, "")

    def test_replace(self):
        data = {"date": "2026-12-13", "title": "Руки", "duration": 30, "note": ""}
        response = self.client.put(self.detail, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(Workout.objects.filter(pk=self.workout.pk, **data).exists())

    def test_partial_update(self):
        response = self.client.patch(self.detail, {"duration": 60}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.workout.refresh_from_db()
        self.assertEqual(self.workout.duration, 60)
        self.assertEqual(self.workout.title, self.data["title"])

    def test_delete(self):
        response = self.client.delete(self.detail)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Workout.objects.filter(pk=self.workout.pk).exists())

    def test_invalid_input(self):
        for field, value in (("title", " "), ("date", "2026-02-30"), ("duration", -1), ("duration", 0)):
            with self.subTest(field=field, value=value):
                data = {**self.data, field: value}
                response = self.client.post(self.url, data, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(field, response.data)
        self.assertEqual(Workout.objects.count(), 1)

    def test_required_fields(self):
        response = self.client.post(self.url, {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(set(response.data), {"date", "title"})

    def test_missing_workout(self):
        self.workout.delete()
        for method in ("get", "put", "patch", "delete"):
            with self.subTest(method=method):
                response = getattr(self.client, method)(self.detail)
                self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
