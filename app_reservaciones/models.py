from django.db import models


class clientes(models.Model):
    nombre_cliente = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    fecha_registro = models.DateField()
    foto_cliente = models.ImageField(upload_to='img_clientes/', blank=True, null=True)

    def __str__(self):
        return self.nombre_cliente

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class reservaciones(models.Model):
    id_cliente = models.ForeignKey(clientes, on_delete=models.CASCADE, related_name='reservaciones')
    telefono = models.CharField(max_length=15)
    fecha_reserva = models.DateField()
    hora_reserva = models.TimeField()
    num_personas = models.IntegerField()

    def __str__(self):
        return f"reservacion - {self.fecha_reserva} a las {self.hora_reserva}"

    class Meta:
        verbose_name = "Reservación"
        verbose_name_plural = "Reservaciones"

