from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from booking.models import Appointment, Review, Specialist, Specialization


class Command(BaseCommand):
    help = "Laduje przykladowe dane do aplikacji booking (specjalizacje, specjalisci, terminy, opinie)."

    def handle(self, *args, **options):
        specializations = {}
        for name in [
            "Terapia poznawczo-behawioralna",
            "Psychologia dziecieca",
            "Terapia par",
            "Psychoterapia psychodynamiczna",
        ]:
            spec, _ = Specialization.objects.get_or_create(name=name)
            specializations[name] = spec

        specialists_data = [
            {
                "first_name": "Anna",
                "last_name": "Nowak",
                "defaults": {
                    "bio": "Specjalizuje sie w terapii poznawczo-behawioralnej osob dorosłych.",
                    "mode": Specialist.MODE_ONLINE,
                    "price": 210,
                },
                "specializations": ["Terapia poznawczo-behawioralna"],
            },
            {
                "first_name": "Piotr",
                "last_name": "Wisniewski",
                "defaults": {
                    "bio": "Prowadzi terapie par oraz konsultacje dla osob w kryzysie zwiazkowym.",
                    "mode": Specialist.MODE_STACJONARNIE,
                    "price": 180,
                },
                "specializations": ["Terapia par"],
            },
            {
                "first_name": "Maria",
                "last_name": "Zielinska",
                "defaults": {
                    "bio": "Psychoterapeutka psychodynamiczna, pracuje z dorosłymi i młodzieza.",
                    "mode": Specialist.MODE_HYBRYDOWO,
                    "price": 220,
                },
                "specializations": ["Psychoterapia psychodynamiczna"],
            },
            {
                "first_name": "Ewa",
                "last_name": "Lis",
                "defaults": {
                    "bio": "Psycholog dziecięcy, wspiera dzieci i rodziców w sytuacjach trudnych.",
                    "mode": Specialist.MODE_STACJONARNIE,
                    "price": 210,
                },
                "specializations": ["Psychologia dziecieca"],
            },
        ]

        specialists = []
        for entry in specialists_data:
            specialist, _ = Specialist.objects.update_or_create(
                first_name=entry["first_name"],
                last_name=entry["last_name"],
                defaults=entry["defaults"],
            )
            specialist.specializations.set(
                [specializations[name] for name in entry["specializations"]]
            )
            specialists.append(specialist)

        Appointment.objects.all().delete()
        Review.objects.all().delete()

        now = timezone.now().replace(minute=0, second=0, microsecond=0)
        for i, specialist in enumerate(specialists):
            Appointment.objects.create(
                specialist=specialist,
                starts_at=now + timedelta(days=i + 1, hours=9),
                status="free",
            )
            Appointment.objects.create(
                specialist=specialist,
                starts_at=now + timedelta(days=i + 1, hours=11),
                status="free",
            )
            Appointment.objects.create(
                specialist=specialist,
                starts_at=now + timedelta(days=i + 1, hours=14),
                status="booked",
                patient_name=f"Pacjent testowy {i + 1}",
                patient_email=f"pacjent{i + 1}@example.com",
            )

        reviews_data = [
            (specialists[0], "Kasia", 5, "Bardzo pomocne sesje, polecam."),
            (specialists[0], "Tomasz", 4, "Profesjonalne podejscie."),
            (specialists[1], "Agnieszka", 5, "Terapia pomogla naszej relacji."),
            (specialists[2], "Pawel", 4, "Duza wiedza i spokojne podejscie."),
            (specialists[3], "Marta", 5, "Swietny kontakt z dzieckiem."),
        ]
        for specialist, author_name, rating, comment in reviews_data:
            Review.objects.create(
                specialist=specialist,
                author_name=author_name,
                rating=rating,
                comment=comment,
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Gotowe! Zaladowano: 4 specjalizacje, 4 specjalistow, "
                "12 terminow i 5 opinii."
            )
        )
