from django.db import models

# Create your models here.

class Vuelo(models.Model):
    id = models.CharField(primary_key=True, max_length=6)
    origin_country = models.CharField(max_length=100, verbose_name="Origin Country")
    call_sign = models.CharField(max_length=100, verbose_name="Call Sign")
    longitude = models.FloatField(verbose_name="Longitude")
    latitude = models.FloatField(verbose_name="Latitude")
    velocity = models.FloatField(verbose_name="Velocity", null=True)
    track = models.FloatField(verbose_name="True Track", null=True)
    last_seen = models.DateTimeField(verbose_name="Last seen", auto_now=True)


    class Meta:
        verbose_name = 'Vuelo'
        verbose_name_plural = 'Vuelos'
        ordering = ['origin_country']

    def __str__(self):
        return f"ID: {self.id}, Call sign: {self.call_sign}"