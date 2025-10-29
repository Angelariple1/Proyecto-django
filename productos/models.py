from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField(default=0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nombre
    
    @property
    def estado_inventario(self):
        if self.cantidad == 0:
            return "Agotado"
        elif self.cantidad < 10:
            return "Bajo"
        else:
            return "Disponible"
