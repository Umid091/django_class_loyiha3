from django.db import models

from django.db import models



class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    passport = models.CharField(max_length=9, unique=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ('active', 'Ijarada'),
        ('completed', 'Qaytarildi'),
        ('cancelled', 'Bekor qilindi'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    car = models.ForeignKey('cars.Car', on_delete=models.PROTECT)  # cars appdan Car modelini oladi
    taken_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    total_sum = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.client.name} - {self.car.name}"
