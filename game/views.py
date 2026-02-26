from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum
from .models import Level, Attempt
from django.contrib.auth.decorators import login_required


def play(request):
    level_number = request.GET.get('level', 1)
    level = get_object_or_404(Level, number=level_number)
    return render(request, 'game/play.html', {'level' : level})

def leaderboard(request):
    rows = (
        Attempt.objects
        .filter(is_success=True)
        .values('user__username')
        .annotate(total_points=Sum('points'))
        .order_by('-total_points')[:20]
    )
    return render(request, 'game/leaderboard.html', {'rows': rows})
@login_required
def add_test_result(request):
    if request.method == 'POST':
        level_number = request.POST.get('level', 1)
        level = get_object_or_404(Level, number=level_number)

        Attempt.objects.create(
            user=request.user,
            level=level,
            is_success=True,
            moves=12,
            time_seconds=35,
            points=level.base_points
        )
    return redirect('leaderboard')


