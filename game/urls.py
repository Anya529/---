from django.urls import path
from . import views

urlpatterns = [
    path('', views.play, name='game_play'),
]
