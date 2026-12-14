from django.contrib import admin

from .models import Deporte, Equipo, Torneo

admin.site.register([Deporte, Equipo, Torneo])
