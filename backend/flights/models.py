from django.db import models

# Create your models here.

class Vuelo(models.Model):
    id = models.CharField(primary_key=True, max_length=6)
    origin_country = models.CharField(max_length=100, verbose_name="Origin Country")
    call_sign = models.CharField(max_length=100, verbose_name="Call Sign")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, verbose_name="Longitude")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, verbose_name="Latitude")
    last_seen = models.DateTimeField(verbose_name="Last seen", auto_now=True)

    class Meta:
        verbose_name = 'Vuelo'
        verbose_name_plural = 'Vuelos'
        ordering = ['origin_country']

    def __str__(self):
        return f"ID: {self.id}, Call sign: {self.call_sign}"