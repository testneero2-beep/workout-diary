from rest_framework import serializers, viewsets

from .models import Workout


class WorkoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workout
        fields = ("id", "date", "title", "duration", "note")
        extra_kwargs = {"duration": {"min_value": 1}}


class WorkoutViewSet(viewsets.ModelViewSet):
    queryset = Workout.objects.all()
    serializer_class = WorkoutSerializer
