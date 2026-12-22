from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from .models import Exercise, Workout, WorkoutSet


class FillDemoTest(TestCase):
    def test_fill_demo(self):
        call_command('fill_demo', stdout=StringIO())
        self.assertEqual(Exercise.objects.count(), 4)
        self.assertEqual(Workout.objects.count(), 4)
        self.assertEqual(WorkoutSet.objects.count(), 10)

    def test_exercises_not_duplicated(self):
        call_command('fill_demo', stdout=StringIO())
        call_command('fill_demo', stdout=StringIO())
        self.assertEqual(Exercise.objects.count(), 4)
        self.assertEqual(Workout.objects.count(), 8)

    def test_clear(self):
        call_command('fill_demo', stdout=StringIO())
        call_command('fill_demo', '--clear', stdout=StringIO())
        self.assertEqual(Workout.objects.count(), 4)
        self.assertEqual(WorkoutSet.objects.count(), 10)

    def test_reuses_first_duplicate_in_matching_group(self):
        other = Exercise.objects.create(name='Жим лёжа', muscle_group='arms')
        first = Exercise.objects.create(name='Жим лёжа', muscle_group='chest')
        duplicate = Exercise.objects.create(name='Жим лёжа', muscle_group='chest')

        call_command('fill_demo', stdout=StringIO())

        self.assertEqual(Exercise.objects.filter(name='Жим лёжа').count(), 3)
        self.assertEqual(first.sets.count(), 2)
        self.assertFalse(other.sets.exists())
        self.assertFalse(duplicate.sets.exists())
