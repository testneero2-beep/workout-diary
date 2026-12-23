from datetime import date, timedelta

from django.core.management.base import BaseCommand

from workouts.models import Exercise, Workout, WorkoutSet


class Command(BaseCommand):
    help = 'Заполняет базу тестовыми упражнениями и тренировками'

    def add_arguments(self, parser):
        parser.add_argument('--clear', action='store_true', help='Удалить старые данные перед заполнением')

    def handle(self, *args, **options):
        if options['clear']:
            Workout.objects.all().delete()
            Exercise.objects.all().delete()

        exercises = {}
        for name, group in [
            ('Присед со штангой', 'legs'),
            ('Жим лёжа', 'chest'),
            ('Подтягивания', 'back'),
            ('Жим стоя', 'shoulders'),
        ]:
            exercise = Exercise.objects.filter(name=name, muscle_group=group).order_by('pk').first()
            if exercise is None:
                exercise = Exercise.objects.create(name=name, muscle_group=group)
            exercises[name] = exercise

        # дни назад, название, подходы (упражнение, вес, повторения)
        workouts = [
            (14, 'Ноги', [('Присед со штангой', 70, 8), ('Присед со штангой', 75, 6)]),
            (10, 'Верх', [('Жим лёжа', 55, 10), ('Подтягивания', 0, 10), ('Жим стоя', 35, 8)]),
            (7, 'Ноги', [('Присед со штангой', 75, 8), ('Присед со штангой', 80, 6)]),
            (3, 'Верх', [('Жим лёжа', 60, 8), ('Подтягивания', 0, 12), ('Жим стоя', 40, 8)]),
        ]
        today = date.today()
        for days_ago, title, sets in workouts:
            workout = Workout.objects.create(date=today - timedelta(days=days_ago), title=title, duration=60)
            for name, weight, reps in sets:
                WorkoutSet.objects.create(workout=workout, exercise=exercises[name], weight=weight, reps=reps)

        self.stdout.write(self.style.SUCCESS(f'Добавлено тренировок: {len(workouts)}'))
