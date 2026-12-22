from django.urls import path

from . import views

app_name = 'workouts'

urlpatterns = [
    path('', views.index, name='index'),
    path('exercises/', views.ExerciseListView.as_view(), name='exercise_list'),
    path('exercises/add/', views.ExerciseCreateView.as_view(), name='exercise_add'),
    path('exercises/<int:pk>/edit/', views.ExerciseUpdateView.as_view(), name='exercise_edit'),
    path('exercises/<int:pk>/delete/', views.ExerciseDeleteView.as_view(), name='exercise_delete'),
]
