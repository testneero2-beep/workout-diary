from django.urls import include, path
from rest_framework.routers import SimpleRouter

from workouts.workout_api import WorkoutViewSet

router = SimpleRouter()
router.register("workouts", WorkoutViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
    path("", include("workouts.urls")),
]
