from django.shortcuts import render
from .models import Movie, Show

def home(request):
    latest_movies = Movie.objects.order_by('release_date')[:8]

    context = {
        'movies': latest_movies
    }

    return render(request, 'core/home.html', context)


def movie_detail(request, pk):
    movie = Movie.objects.get(pk=pk)
    shows = Show.objects.filter(movie=movie).order_by('show_time')
    print(shows)

    context = {
        'movie': movie,
        'shows': shows
    }
    print(context)
    
    return render(request, 'core/movie_detail.html', context)
    
