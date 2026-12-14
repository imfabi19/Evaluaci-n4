from django.db import models

# Create your models here.
class Alumno(models.Model):
    rut= models.CharField(max_length=12, unique = True)
    apellidos = models.CharField(max_length=12)
    nombres = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    carrera = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name_plural = 'Alumnos'
        ordering = ['nombres']
        
    def __str__(self):
        return f'{self.nombres}, {self.apellidos}, {self.rut}'

class Asignatura_Semestre(models.Model):
    codigo = models.CharField(max_length=10)
    nombre = models.CharField(max_length=100)
    semestre = models.CharField(max_length=6)
    nota_final = models.DecimalField(max_digits=2, decimal_places=1)

    class Meta:
        verbose_name_plural = 'Asignaturas'
        ordering = ['nombre']
    def __str__(self):
        return f'{self.nombre}, {self.semestre}, {self.nota_final}'

