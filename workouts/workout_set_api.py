from decimal import Decimal

from rest_framework import serializers, viewsets

from .models import WorkoutSet


class WorkoutSetSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutSet
        fields = ("id", "workout", "exercise", "weight", "reps")
        extra_kwargs = {
            "weight": {"min_value": Decimal("0")},
            "reps": {"min_value": 1},
        }


class WorkoutSetFilter(serializers.Serializer):
    workout = serializers.IntegerField(required=False, min_value=1, max_value=2**63 - 1)


class WorkoutSetViewSet(viewsets.ModelViewSet):
    queryset = WorkoutSet.objects.all()
    serializer_class = WorkoutSetSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action != "list":
            return queryset
        params = WorkoutSetFilter(data=self.request.query_params)
        params.is_valid(raise_exception=True)
        return queryset.filter(**params.validated_data)
