from django.shortcuts import render
from .models import Movie

def home(request):
    movies = Movie.objects.order_by('-id')[:10]  # последние 10 фильмов
    return render(request, 'my_site/home.html', {'movies': movies})
