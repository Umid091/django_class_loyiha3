from django.db import models

class Car(models.Model):
    FUEL_CHOICES = [
        ('benzin', 'Benzin'),
        ('metan', 'Metan'),
        ('elektro', 'Elektro'),
    ]
    name=models.CharField(max_length=40)
    davlat_raqami=models.TextField()
    rangi=models.CharField(max_length=30)

    def __str__(self):
        return f'|{self.name}|'

class Brand(models.Model):
    name = models.CharField(max_length=50, unique=True)
    country = models.CharField(max_length=50, blank=True) # Qaysi davlatniki

    def __str__(self):
        return self.name






