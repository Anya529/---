from django.contrib import admin
from .models import Level, Attempt


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'width', 'height', 'base_points')
    search_fields = ('title',)


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'level', 'is_success', 'moves', 'time_seconds', 'points', 'created_at')
    list_filter = ('is_success', 'level')
