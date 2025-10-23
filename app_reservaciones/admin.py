from django.contrib import admin
from .models import clientes, reservaciones

admin.site.register(clientes)
admin.site.register(reservaciones)