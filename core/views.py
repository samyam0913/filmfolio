from django.shortcuts import render, redirect

from core.forms import RegisterForm
from django.contrib.auth.models import User 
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

    context = {
        'movie': movie,
        'shows': shows
    }

    return render(request, 'core/movie_detail.html', context)


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            # data = form.cleaned_data
            # User.objects.create_user(
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                password=data['password']
            )

            return redirect('login') # name in urls.py is 'login'

        else:
            # print("Form is invalid")
            # print(form.errors)
            return render(request, 'core/register.html', {
                # 'errors': form.errors
                'form': form
                }
            )

    return render(request, 'core/register.html')


def login_view(request):
    if request.method == 'POST':
        print(request.POST)
    return render(request, 'core/login.html')
    
