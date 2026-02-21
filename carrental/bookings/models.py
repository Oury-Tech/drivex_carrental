from django.db import models
from django.contrib.auth.models import User
from cars.models import Car
from decimal import Decimal


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('active', 'En cours'),
        ('completed', 'Terminée'),
        ('cancelled', 'Annulée'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    pickup_location = models.CharField(max_length=200, default='Agence principale')
    dropoff_location = models.CharField(max_length=200, default='Agence principale')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Options supplémentaires
    insurance = models.BooleanField(default=False)
    gps = models.BooleanField(default=False)
    child_seat = models.BooleanField(default=False)

    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Réservation #{self.pk} - {self.user.username} - {self.car}"

    @property
    def duration(self):
        return (self.end_date - self.start_date).days

    def calculate_total(self):
        days = self.duration
        base = self.car.price_per_day * days
        extras = Decimal('0')
        if self.insurance:
            extras += Decimal('15') * days
        if self.gps:
            extras += Decimal('5') * days
        if self.child_seat:
            extras += Decimal('7') * days
        return base + extras

    @property
    def status_color(self):
        colors = {
            'pending': 'orange',
            'confirmed': 'blue',
            'active': 'green',
            'completed': 'gray',
            'cancelled': 'red',
        }
        return colors.get(self.status, 'gray')
