
from django.urls import path, include
from rest_framework import routers
from . import views  # Importa el módulo views completo


# Crea el router para registrar las rutas
router = routers.DefaultRouter()
# Registro para el modelo de usuarios
router.register(r'usuarios', views.UsuarioViewSet)

# Define las URLs y conecta el router
urlpatterns = [
    path('', include(router.urls)),  # Incluye las rutas del router
]
