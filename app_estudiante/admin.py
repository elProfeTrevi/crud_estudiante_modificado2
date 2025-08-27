# app_estudiante/admin.py
from django.contrib import admin
from .models import Estudiante  # ← Asegúrate de importar tu modelo

# Registra tu modelo aquí
admin.site.register(Estudiante)