from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100)
    shield = models.ImageField(upload_to='shields/') # Foto del escudo (cuadrada)
    banner = models.ImageField(upload_to='banners/') # Foto de internet (alargada)

    def __str__(self):
        return self.name

from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=50)
    team = models.ForeignKey(
        'Team',
        on_delete=models.CASCADE,
        related_name='players'
    )

    # 👇 ESTE ES EL NUEVO CAMPO
    photo = models.ImageField(upload_to='players/', null=True, blank=True)

    def __str__(self):
        return self.name