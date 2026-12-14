import random
from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from torneos.models import Deporte, Equipo, Torneo


class Command(BaseCommand):
    help = 'Genera datos de ejemplo con Faker (borra los anteriores)'

    def handle(self, *args, **options):
        fake = Faker('es_ES')
        if Deporte.objects.exists():
            self.stdout.write('Ya hay datos, no se genera nada.')
            return

        base = [('Baloncesto', 5), ('Pádel', 2), ('Tenis de mesa', 1), ('Fútbol sala', 5),
                ('Balonmano', 7), ('Voleibol', 6)]
        deportes = [Deporte.objects.create(nombre=n, jugadores_por_equipo=j,
                                           descripcion=fake.sentence(nb_words=10)) for n, j in base]

        for i in range(12):
            Equipo.objects.create(nombre=f'{fake.word().capitalize()} {fake.city()}'[:80],
                                  ciudad=fake.city(), deporte=deportes[i % len(deportes)])

        hoy = timezone.localdate()
        for deporte in deportes:
            inicio = hoy + timedelta(days=random.randint(-20, 30))
            Torneo.objects.create(nombre=f'Copa {fake.last_name()} de {deporte.nombre}',
                                  deporte=deporte, estado=random.choice(['abierto', 'en_curso', 'finalizado']),
                                  fecha_inicio=inicio,
                                  fecha_fin=inicio + timedelta(days=random.randint(5, 30)))
        self.stdout.write(self.style.SUCCESS('Datos generados.'))
