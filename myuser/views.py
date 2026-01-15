from django.shortcuts import render

# Create your views here.
# apps/usuarios/views.py
from rest_framework import viewsets
from .models import Usuario
from .serializer import UsuarioSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
