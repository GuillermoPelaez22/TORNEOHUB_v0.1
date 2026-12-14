from django.db import models


class Deporte(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    descripcion = models.TextField(blank=True)
    jugadores_por_equipo = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return self.nombre


class Equipo(models.Model):
    nombre = models.CharField(max_length=80)
    ciudad = models.CharField(max_length=60)
    escudo = models.ImageField(upload_to='escudos/', blank=True, null=True)
    deporte = models.ForeignKey(Deporte, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre


class Torneo(models.Model):
    ESTADOS = [
        ('abierto', 'Inscripción abierta'),
        ('en_curso', 'En curso'),
        ('finalizado', 'Finalizado'),
    ]
    nombre = models.CharField(max_length=100)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    estado = models.CharField(max_length=12, choices=ESTADOS, default='abierto')
    reglamento = models.FileField(upload_to='reglamentos/', blank=True, null=True)
    deporte = models.ForeignKey(Deporte, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
