from django import forms

from .models import Deporte, Equipo, Torneo


# ---------- Formularios de crear y editar ----------
class DeporteForm(forms.ModelForm):
    class Meta:
        model = Deporte
        fields = ['nombre', 'descripcion', 'jugadores_por_equipo']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),               # widget: Textarea
            'jugadores_por_equipo': forms.NumberInput(attrs={'min': 1}),    # widget: NumberInput
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()
        if len(nombre) < 3:
            raise forms.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return nombre

    def clean_jugadores_por_equipo(self):
        jugadores = self.cleaned_data['jugadores_por_equipo']
        if jugadores < 1 or jugadores > 30:
            raise forms.ValidationError('Debe haber entre 1 y 30 jugadores por equipo.')
        return jugadores


class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = ['nombre', 'ciudad', 'deporte', 'escudo']
        widgets = {
            'deporte': forms.Select(),                                      # widget: Select
            'escudo': forms.ClearableFileInput(attrs={'accept': 'image/*'}),  # widget: ClearableFileInput
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()
        if len(nombre) < 3:
            raise forms.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return nombre

    def clean_ciudad(self):
        ciudad = self.cleaned_data['ciudad'].strip()
        if any(letra.isdigit() for letra in ciudad):
            raise forms.ValidationError('La ciudad no puede contener números.')
        return ciudad


class TorneoForm(forms.ModelForm):
    class Meta:
        model = Torneo
        fields = ['nombre', 'deporte', 'estado', 'fecha_inicio', 'fecha_fin', 'reglamento']
        widgets = {
            'estado': forms.RadioSelect(),                                   # widget: RadioSelect
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),  # widget: DateInput
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'reglamento': forms.ClearableFileInput(),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre'].strip()
        if len(nombre) < 3:
            raise forms.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return nombre

    def clean(self):
        datos = super().clean()
        inicio = datos.get('fecha_inicio')
        fin = datos.get('fecha_fin')
        if inicio and fin and fin < inicio:
            self.add_error('fecha_fin', 'La fecha de fin no puede ser anterior a la de inicio.')
        return datos


# ---------- Formularios de búsqueda (3 campos cada uno) ----------
class BuscaDeporte(forms.Form):
    nombre = forms.CharField(required=False)
    descripcion = forms.CharField(required=False, label='Descripción')
    min_jugadores = forms.IntegerField(required=False, min_value=1, label='Jugadores (mínimo)')


class BuscaEquipo(forms.Form):
    nombre = forms.CharField(required=False)
    ciudad = forms.CharField(required=False)
    deporte = forms.ModelChoiceField(queryset=Deporte.objects.all(), required=False)


class BuscaTorneo(forms.Form):
    nombre = forms.CharField(required=False)
    estado = forms.ChoiceField(choices=[('', 'Todos')] + Torneo.ESTADOS, required=False)
    desde = forms.DateField(required=False, label='Empieza desde',
                            widget=forms.DateInput(attrs={'type': 'date'}))
