from django.db import models

# Create your models here.
class Idioma(models.Model):
    nombre=models.CharField(max_length=100)
    nivel=models.CharField(max_length=1, choices=(('1', 'Facil'), ('2', 'Medio'), ('3', 'Dificil')), default='1')
    region=models.CharField(max_length=100)
    descripcion=models.TextField()

    def __str__(self):
        return f'Idioma: {self.nombre} {self.nivel} {self.region} {self.descripcion}'