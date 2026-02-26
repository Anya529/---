from django.urls import path
from . import views

urlpatterns = [
    path('', views.play, name='game_play'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('add-test-result/', views.add_test_result, name='add_test_result'),
]
