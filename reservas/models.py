# reservas/models.py

from django.db import models
from canchas.models import Cancha 
from usuarios.models import Usuario 

class Reserva(models.Model):
    
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    cancha = models.ForeignKey(Cancha, on_delete=models.CASCADE)
    
   
    fecha_reserva = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    

    cantidad_jugadores = models.PositiveIntegerField(default=10)

    # Estado de la Reserva
    ESTADOS = (
        ('Pendiente', 'Pendiente de Pago'),
        ('Confirmada', 'Confirmada'),
        ('Cancelada', 'Cancelada'),
    )
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
    
  

    class Meta:

        unique_together = ('cancha', 'fecha_reserva', 'hora_inicio') 

    def __str__(self):
        return f"Reserva de {self.usuario.username} en {self.cancha.nombre} ({self.fecha_reserva})"