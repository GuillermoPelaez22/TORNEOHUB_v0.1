from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (BuscaDeporte, BuscaEquipo, BuscaTorneo, DeporteForm, EquipoForm,
                    TorneoForm)
from .models import Deporte, Equipo, Torneo


def inicio(request):
    contexto = {
        'torneos': Torneo.objects.exclude(estado='finalizado').order_by('fecha_inicio')[:5],
        'total_deportes': Deporte.objects.count(),
        'total_equipos': Equipo.objects.count(),
        'total_torneos': Torneo.objects.count(),
    }
    return render(request, 'torneos/inicio.html', contexto)


# ======================= DEPORTE =======================
def deporte_lista(request):
    form = BuscaDeporte(request.GET or None)
    deportes = Deporte.objects.all()
    if form.is_valid():
        if form.cleaned_data['nombre']:
            deportes = deportes.filter(nombre__icontains=form.cleaned_data['nombre'])
        if form.cleaned_data['descripcion']:
            deportes = deportes.filter(descripcion__icontains=form.cleaned_data['descripcion'])
        if form.cleaned_data['min_jugadores']:
            deportes = deportes.filter(jugadores_por_equipo__gte=form.cleaned_data['min_jugadores'])
    return render(request, 'torneos/deporte_lista.html', {'deportes': deportes, 'form': form})


def deporte_crear(request):
    form = DeporteForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Deporte creado.')
        return redirect('deporte_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Nuevo deporte', 'volver': 'deporte_lista'})


def deporte_editar(request, pk):
    deporte = get_object_or_404(Deporte, pk=pk)
    form = DeporteForm(request.POST or None, instance=deporte)
    if form.is_valid():
        form.save()
        messages.success(request, 'Deporte actualizado.')
        return redirect('deporte_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Editar deporte', 'volver': 'deporte_lista'})


def deporte_eliminar(request, pk):
    deporte = get_object_or_404(Deporte, pk=pk)
    if request.method == 'POST':
        deporte.delete()
        messages.success(request, 'Deporte eliminado.')
        return redirect('deporte_lista')
    return render(request, 'torneos/eliminar.html',
                  {'objeto': deporte, 'titulo': 'Eliminar deporte', 'volver': 'deporte_lista'})


# ======================= EQUIPO =======================
def equipo_lista(request):
    form = BuscaEquipo(request.GET or None)
    equipos = Equipo.objects.all()
    if form.is_valid():
        if form.cleaned_data['nombre']:
            equipos = equipos.filter(nombre__icontains=form.cleaned_data['nombre'])
        if form.cleaned_data['ciudad']:
            equipos = equipos.filter(ciudad__icontains=form.cleaned_data['ciudad'])
        if form.cleaned_data['deporte']:
            equipos = equipos.filter(deporte=form.cleaned_data['deporte'])
    return render(request, 'torneos/equipo_lista.html', {'equipos': equipos, 'form': form})


def equipo_crear(request):
    form = EquipoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Equipo creado.')
        return redirect('equipo_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Nuevo equipo', 'volver': 'equipo_lista'})


def equipo_editar(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    form = EquipoForm(request.POST or None, request.FILES or None, instance=equipo)
    if form.is_valid():
        form.save()
        messages.success(request, 'Equipo actualizado.')
        return redirect('equipo_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Editar equipo', 'volver': 'equipo_lista'})


def equipo_eliminar(request, pk):
    equipo = get_object_or_404(Equipo, pk=pk)
    if request.method == 'POST':
        equipo.delete()
        messages.success(request, 'Equipo eliminado.')
        return redirect('equipo_lista')
    return render(request, 'torneos/eliminar.html',
                  {'objeto': equipo, 'titulo': 'Eliminar equipo', 'volver': 'equipo_lista'})


# ======================= TORNEO =======================
def torneo_lista(request):
    form = BuscaTorneo(request.GET or None)
    torneos = Torneo.objects.all().order_by('-fecha_inicio')
    if form.is_valid():
        if form.cleaned_data['nombre']:
            torneos = torneos.filter(nombre__icontains=form.cleaned_data['nombre'])
        if form.cleaned_data['estado']:
            torneos = torneos.filter(estado=form.cleaned_data['estado'])
        if form.cleaned_data['desde']:
            torneos = torneos.filter(fecha_inicio__gte=form.cleaned_data['desde'])
    return render(request, 'torneos/torneo_lista.html', {'torneos': torneos, 'form': form})


def torneo_crear(request):
    form = TorneoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Torneo creado.')
        return redirect('torneo_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Nuevo torneo', 'volver': 'torneo_lista'})


def torneo_editar(request, pk):
    torneo = get_object_or_404(Torneo, pk=pk)
    form = TorneoForm(request.POST or None, request.FILES or None, instance=torneo)
    if form.is_valid():
        form.save()
        messages.success(request, 'Torneo actualizado.')
        return redirect('torneo_lista')
    return render(request, 'torneos/form.html',
                  {'form': form, 'titulo': 'Editar torneo', 'volver': 'torneo_lista'})


def torneo_eliminar(request, pk):
    torneo = get_object_or_404(Torneo, pk=pk)
    if request.method == 'POST':
        torneo.delete()
        messages.success(request, 'Torneo eliminado.')
        return redirect('torneo_lista')
    return render(request, 'torneos/eliminar.html',
                  {'objeto': torneo, 'titulo': 'Eliminar torneo', 'volver': 'torneo_lista'})
