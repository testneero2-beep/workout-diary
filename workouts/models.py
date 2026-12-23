from django.db import models


class Exercise(models.Model):
    MUSCLE_GROUPS = [
        ('chest', 'Грудь'),
        ('back', 'Спина'),
        ('legs', 'Ноги'),
        ('shoulders', 'Плечи'),
        ('arms', 'Руки'),
        ('abs', 'Пресс'),
    ]

    name = models.CharField('Название', max_length=100)
    muscle_group = models.CharField('Группа мышц', max_length=20, choices=MUSCLE_GROUPS)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Упражнение'
        verbose_name_plural = 'Упражнения'
        ordering = ['name']

    def __str__(self):
        return self.name


class Workout(models.Model):
    date = models.DateField('Дата')
    title = models.CharField('Название', max_length=100)
    duration = models.PositiveIntegerField('Длительность, мин', null=True, blank=True)
    note = models.TextField('Заметка', blank=True)

    class Meta:
        verbose_name = 'Тренировка'
        verbose_name_plural = 'Тренировки'
        ordering = ['-date']

    def __str__(self):
        return f'{self.title} ({self.date})'


class WorkoutSet(models.Model):
    workout = models.ForeignKey(
        Workout, on_delete=models.CASCADE, related_name='sets', verbose_name='Тренировка'
    )
    exercise = models.ForeignKey(
        Exercise, on_delete=models.CASCADE, related_name='sets', verbose_name='Упражнение'
    )
    weight = models.DecimalField('Вес, кг', max_digits=5, decimal_places=1, default=0)
    reps = models.PositiveIntegerField('Повторения')

    class Meta:
        verbose_name = 'Подход'
        verbose_name_plural = 'Подходы'
        ordering = ['id']

    def __str__(self):
        return f'{self.exercise} {self.weight} кг x {self.reps}'
