from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from core.forms import RegisterForm
from django.contrib.auth.models import User 
from django.contrib.auth import login, logout, authenticate

from .models import Movie, Show
import re

def home(request):
    latest_movies = Movie.objects.filter(
        show__show_time__gt=timezone.now()
    ).distinct().order_by('release_date')[:10]
    # latest_movies = Movie.objects.order_by('release_date')[:10]

    context = {
        'movies': latest_movies
    }

    return render(request, 'core/home.html', context)


def movie_detail(request, pk):
    movie = Movie.objects.get(pk=pk)
    shows = Show.objects.filter(
        movie=movie,
        show_time__gt=timezone.now()
    ).order_by('show_time')

    now = timezone.now()

    for show in shows:
        remaining = show.show_time - now
        total_minutes = int(remaining.total_seconds() // 60)

        show.remaining_days = total_minutes // (24 * 60)
        show.remaining_hours = (total_minutes % (24 * 60)) // 60
        show.remaining_minutes = total_minutes % 60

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
            User.objects.create_user(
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
        # print (request.POST.get("username")) # same as print(request.POST["username"])
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # print("User exists!!!")
            login(request, user)
            print("LOGIN SUCCESSFUL!")
            return redirect("movie_list")
        
        else:
            print("User does not exist!!!")

    return render(request, 'core/login.html')
    

def logout_view(request):
    logout(request)
    return redirect('movie_list')


def hall_seats_view(request, show_id):
    # show = Show.objects.get(id=show_id)
    # seats = show.cinemahall.seat_set.all()

    # context = {
    #     'show': show,
    #     'seats': seats
    # }

    # return render(request, 'core/hall_seats.html', context)
    show = get_object_or_404(Show, pk=show_id)
    # print(show.cinemahall.seat_set.all())  
    # seats = show.cinemahall.seats.all().order_by('name')
    
    seats = sorted(
        show.cinemahall.seats.all(),
        key=lambda seat: (
            seat.name[0],
            int(re.search(r'\d+', seat.name).group())
        )
    )    
    context = {
        'show': show,
        'seats': seats
        
    }  
    return render(request, 'core/hall_seats.html', context)
