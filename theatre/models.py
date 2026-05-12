from django.db import models
from django.contrib.auth.models import AbstractUser
from rest_framework.exceptions import ValidationError


class User(AbstractUser):
    pass


class Play(models.Model):
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.title

class Actor(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)


class Genre(models.Model):
    name = models.CharField(max_length=255)


class TheatreHall(models.Model):
    name = models.CharField(max_length=255)
    rows = models.IntegerField()
    seats_in_row = models.IntegerField()

class Performance(models.Model):
    play = models.ForeignKey(Play, related_name='performances', on_delete=models.CASCADE)
    theatre_hall = models.ForeignKey(TheatreHall, related_name='performances', on_delete=models.CASCADE)
    show_time = models.DateTimeField()

class Reservation(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, related_name="reservations", on_delete=models.CASCADE)

class Ticket(models.Model):
    row = models.IntegerField()
    seat = models.IntegerField()
    performance = models.ForeignKey(Performance, related_name='tickets', on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, related_name='tickets', on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["performance", "row", "seat"],
                name="unique_ticket_seat_per_performance",
            )
        ]

    @staticmethod
    def validate_ticket(row, seat, theatre_hall, error_to_raise):
        if not (1 <= row <= theatre_hall.rows):
            raise error_to_raise(
                {
                    "row": f"Row number {row} is out of range for {theatre_hall.name} (max: {theatre_hall.rows})"
                }
            )
        if not (1 <= seat <= theatre_hall.seats_in_row):
            raise error_to_raise(
                {
                    "seat": f"Seat number {seat} is out of range for {theatre_hall.name} (max: {theatre_hall.seats_in_row})"
                }
            )

    def clean(self):
        Ticket.validate_ticket(
            self.row,
            self.seat,
            self.performance.theatre_hall,
            ValidationError,
        )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)
