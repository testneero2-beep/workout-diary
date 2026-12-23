from rest_framework import status
from rest_framework.test import APITestCase

from .models import Exercise, Workout, WorkoutSet


class WorkoutSetAPITests(APITestCase):
    url = "/api/sets/"

    def setUp(self):
        workout = Workout.objects.create(title="Ноги", date="2026-12-10")
        exercise = Exercise.objects.create(name="Присед", muscle_group="legs")
        self.data = {"workout": workout.pk, "exercise": exercise.pk, "weight": "42.5", "reps": 8}
        self.item = WorkoutSet.objects.create(workout=workout, exercise=exercise, weight=42.5, reps=8)
        self.detail = f"{self.url}{self.item.pk}/"

    def test_list_and_filter_by_workout(self):
        other = Workout.objects.create(title="Вторая", date="2026-12-11")
        second = WorkoutSet.objects.create(workout=other, exercise=self.item.exercise, reps=12)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([row["id"] for row in response.data], [self.item.pk, second.pk])
        response = self.client.get(self.url, {"workout": other.pk})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual([row["id"] for row in response.data], [second.pk])

    def test_empty_filter_result(self):
        response = self.client.get(self.url, {"workout": self.item.workout_id + 1})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])

    def test_invalid_filter(self):
        for value in ("abc", "0", "-1", "1.5", str(2**63)):
            with self.subTest(value=value):
                response = self.client.get(self.url, {"workout": value})
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("workout", response.data)

    def test_create_without_extra_weight(self):
        data = {**self.data, "weight": 0}
        response = self.client.post(self.url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(WorkoutSet.objects.filter(pk=response.data["id"], **data).exists())

    def test_retrieve(self):
        response = self.client.get(self.detail)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"id": self.item.pk, **self.data})

    def test_replace(self):
        data = {**self.data, "weight": "50.5", "reps": 6}
        response = self.client.put(self.detail, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(WorkoutSet.objects.filter(pk=self.item.pk, **data).exists())

    def test_partial_update(self):
        response = self.client.patch(self.detail, {"reps": 10}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.item.refresh_from_db()
        self.assertEqual(self.item.reps, 10)
        self.assertEqual(str(self.item.weight), "42.5")

    def test_delete(self):
        response = self.client.delete(self.detail)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(WorkoutSet.objects.filter(pk=self.item.pk).exists())
        self.assertTrue(Workout.objects.filter(pk=self.item.workout_id).exists())
        self.assertTrue(Exercise.objects.filter(pk=self.item.exercise_id).exists())

    def test_invalid_data(self):
        cases = [
            ("weight", -1), ("weight", "10.25"), ("reps", 0), ("reps", -1),
            ("reps", 1.5), ("exercise", self.item.exercise_id + 1),
            ("workout", self.item.workout_id + 1),
        ]
        for field, value in cases:
            with self.subTest(field=field, value=value):
                data = {**self.data, field: value}
                response = self.client.post(self.url, data, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn(field, response.data)
        self.assertEqual(WorkoutSet.objects.count(), 1)

    def test_missing_set(self):
        self.item.delete()
        response = self.client.get(self.detail)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
