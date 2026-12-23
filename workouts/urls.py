from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import views
from .workout_set_api import WorkoutSetViewSet

app_name = 'workouts'

router = SimpleRouter()
router.register('sets', WorkoutSetViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', views.index, name='index'),
    path('exercises/', views.ExerciseListView.as_view(), name='exercise_list'),
    path('exercises/add/', views.ExerciseCreateView.as_view(), name='exercise_add'),
    path('exercises/<int:pk>/edit/', views.ExerciseUpdateView.as_view(), name='exercise_edit'),
    path('exercises/<int:pk>/delete/', views.ExerciseDeleteView.as_view(), name='exercise_delete'),
]
