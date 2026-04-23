from django.contrib import admin
from django.urls import path, include # Importe o include aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pokeplus.urls')), # Conecta as rotas do seu app
]