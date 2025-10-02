from django.shortcuts import render
from django.db.models import Avg, Count
from .models import Movie


def index(request):

    movies = Movie.objects.prefetch_related('genres', 'reviews').annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews')
    )

    return render(request, 'index.html', {'movies': movies})