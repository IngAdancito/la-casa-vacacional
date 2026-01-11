from django.contrib import admin
from .models import CategoriaEvento, Propiedad, ImagenPropiedad, ConsultaReserva, VideoEvento, ReservaConfirmada

admin.site.register(CategoriaEvento)
admin.site.register(Propiedad)
admin.site.register(ImagenPropiedad)
admin.site.register(ConsultaReserva)
admin.site.register(VideoEvento)
admin.site.register(ReservaConfirmada)