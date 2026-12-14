from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from decimal import Decimal

# Create your models here.
class Alumno(models.Model):
    rut= models.CharField(max_length=12, unique = True)
    apellidos = models.CharField(max_length=100)
    nombres = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    carrera = models.CharField(max_length=100)

    class Meta:
        ordering = ['nombres']

    def __str__(self):
        return f'{self.nombres}, {self.apellidos}, {self.rut}'

class AsignaturaSemestre(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, related_name='asignaturas')
    codigo = models.CharField(max_length=10)
    nombre = models.CharField(max_length=100)
    semestre = models.CharField(max_length=6)

    nota_final = models.DecimalField(max_digits=2, decimal_places=1,validators=[MinValueValidator(Decimal('4.00')),
    MaxValueValidator(Decimal('7.00'))],
                                     )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['alumno', 'codigo'],name= 'uq_alumno_codigo'),
        ]
    def __str__(self):
        return f'{self.nombre}, {self.semestre}, {self.nota_final}'

