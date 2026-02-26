from django.conf import settings
from django.db import models

class Level(models.Model):
    number = models.PositiveIntegerField(unique=True)
    title = models.CharField(max_length=120)
    width = models.PositiveIntegerField(default=8)
    height = models.PositiveIntegerField(default=8)
    map_json = models.JSONField()
    base_points = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ['number']

    def __str__(self):
        return f'Level {self.number}: {self.title}'


class Attempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    is_success = models.BooleanField(default=False)
    moves = models.PositiveIntegerField(default=0)
    time_seconds = models.PositiveIntegerField(default=0)
    points = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['level', 'user']),
            models.Index(fields=['-points']),
        ]

    def __str__(self):
        return f'{self.user} - L{self.level.number} - {self.points} pts'

