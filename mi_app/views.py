from django.shortcuts import render
from .models import Propiedad, CategoriaEvento, VideoEvento, ReservaConfirmada

def home(request):
    casa = Propiedad.objects.first()
    eventos = CategoriaEvento.objects.all()
    videos = VideoEvento.objects.all()
    
    # Traemos todas las reservas confirmadas
    reservas = ReservaConfirmada.objects.all()
    
    return render(request, 'home.html', {
        'casa': casa,
        'eventos': eventos,
        'videos': videos,
        'reservas': reservas
    })