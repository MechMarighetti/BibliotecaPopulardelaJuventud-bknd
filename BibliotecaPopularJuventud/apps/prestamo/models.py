from django.db import models

class Prestamo(models.Model):
    socio = models.ForeignKey('socio.Socio', on_delete=models.CASCADE, null=True, related_name='prestamos')
    libro = models.ForeignKey('libro.Libro', on_delete=models.CASCADE, null=True, related_name='prestamos')
    fecha_prestamo = models.DateTimeField(auto_now_add=True)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)
    devuelto = models.BooleanField(default=False)

    def __str__(self):
        return f"Prestamo de {self.libro} a {self.socio} el {self.fecha_prestamo.strftime('%Y-%m-%d %H:%M')}"