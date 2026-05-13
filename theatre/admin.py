from django.contrib import admin
from theatre.models import Play, Actor, Genre, TheatreHall, Performance, Reservation, Ticket

# Standard simple registration
admin.site.register(Genre)
admin.site.register(Actor)
admin.site.register(TheatreHall)


# Pro-Tier custom registration with search and list views
@admin.register(Play)
class PlayAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)


@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ("play", "theatre_hall", "show_time")
    list_filter = ("show_time", "play")


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "created_at")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("performance", "row", "seat", "reservation")