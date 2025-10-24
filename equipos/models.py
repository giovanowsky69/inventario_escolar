from django.db import models

class Equipo(models.Model):
    CATEGORIAS = [
        ('Proyector', 'Proyector'),
        ('Notebook', 'Notebook'),
        ('Impresora', 'Impresora'),
        ('Otro', 'Otro'),
    ]

    ESTADOS = [
        ('Operativo', 'Operativo'),
        ('En reparacion', 'En reparación'),
        ('Dado de baja', 'Dado de baja'),
    ]

    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, default='Otro')
    estado = models.CharField(max_length=50, choices=ESTADOS, default='Operativo')
    fecha_ingreso = models.DateField()
    ubicacion = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Equipo'
        verbose_name_plural = 'Equipos'
        ordering = ['-fecha_ingreso', 'nombre']

    def __str__(self):
        return f"{self.nombre} ({self.categoria})"
