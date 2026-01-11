from django.db import models

class CategoriaEvento(models.Model):
    nombre = models.CharField(max_length=100) # Boda, Cumpleaños, Piscina, Vacacional
    precio_por_persona = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    precio_por_hora = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    precio_fijo_dia = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    es_por_horas = models.BooleanField(default=False, help_text="Marcar si se alquila por horas (ej. Cumpleaños)")
    video_portada = models.FileField(upload_to='eventos_videos/', null=True, blank=True)
    
    def __str__(self):
        return self.nombre

class Propiedad(models.Model):
    """Información general de la casa"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    capacidad_personas = models.IntegerField()
    precio_por_noche = models.DecimalField(max_digits=10, decimal_places=2)
    direccion = models.CharField(max_length=255)
    whatsapp_contacto = models.CharField(max_length=20, help_text="Formato: 521234567890")

    def __str__(self):
        return self.nombre

class ImagenPropiedad(models.Model):
    """Galería de fotos de la casa"""
    propiedad = models.ForeignKey(Propiedad, related_name='imagenes', on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='galeria_casa/')
    descripcion = models.CharField(max_length=100, blank=True)

class VideoEvento(models.Model):
    propiedad = models.ForeignKey(Propiedad, related_name='videos', on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200)
    # Cambiamos URLField por FileField
    archivo_video = models.FileField(upload_to='videos_eventos/', null=True, blank=True)
    
    def __str__(self):
        return self.titulo

class ConsultaReserva(models.Model):
    """Datos que deja el cliente en el formulario"""
    nombre_cliente = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    tipo_evento = models.ForeignKey(CategoriaEvento, on_delete=models.SET_NULL, null=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    mensaje = models.TextField()
    creado_el = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Consulta de {self.nombre_cliente} para {self.tipo_evento}"
    
class ReservaConfirmada(models.Model):
    """Fechas que ya están apartadas y no se pueden usar"""
    propiedad = models.ForeignKey(Propiedad, on_delete=models.CASCADE)
    evento = models.CharField(max_length=100, blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()

    def __str__(self):
        return f"Ocupado: {self.fecha_inicio} al {self.fecha_fin}"