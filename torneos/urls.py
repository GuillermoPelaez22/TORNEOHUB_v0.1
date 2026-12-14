from django.urls import path

from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    path('deportes/', views.deporte_lista, name='deporte_lista'),
    path('deportes/nuevo/', views.deporte_crear, name='deporte_crear'),
    path('deportes/<int:pk>/editar/', views.deporte_editar, name='deporte_editar'),
    path('deportes/<int:pk>/eliminar/', views.deporte_eliminar, name='deporte_eliminar'),

    path('equipos/', views.equipo_lista, name='equipo_lista'),
    path('equipos/nuevo/', views.equipo_crear, name='equipo_crear'),
    path('equipos/<int:pk>/editar/', views.equipo_editar, name='equipo_editar'),
    path('equipos/<int:pk>/eliminar/', views.equipo_eliminar, name='equipo_eliminar'),

    path('torneos/', views.torneo_lista, name='torneo_lista'),
    path('torneos/nuevo/', views.torneo_crear, name='torneo_crear'),
    path('torneos/<int:pk>/editar/', views.torneo_editar, name='torneo_editar'),
    path('torneos/<int:pk>/eliminar/', views.torneo_eliminar, name='torneo_eliminar'),
]
