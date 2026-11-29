from django.contrib import admin
from .models import *

admin.site.register(Cinema)

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ["name", "release_date"]

@admin.register(CinemaHall)
class CinemaHallAdmin(admin.ModelAdmin):
    list_display = ["cinema", "name"]

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ["name", "cinemahall"]

@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = ["cinemahall", "movie", "show_time", "price"]

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ["customer", "show", "seat"]