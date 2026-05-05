from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from library.models import Book, Category


class Command(BaseCommand):
    help = "Crea dades inicials per provar l'API."

    def handle(self, *args, **options):
        user, _ = User.objects.get_or_create(username="admin", defaults={"email": "admin@example.com"})
        if not user.has_usable_password():
            user.set_password("Admin123!")
            user.save()

        fiction, _ = Category.objects.get_or_create(
            name="Ficcio",
            defaults={"description": "Llibres de narrativa i novel.la."},
        )
        tech, _ = Category.objects.get_or_create(
            name="Tecnologia",
            defaults={"description": "Llibres relacionats amb informatica i programacio."},
        )

        Book.objects.get_or_create(
            isbn="9788473292000",
            defaults={
                "title": "La placa del diamant",
                "author": "Merce Rodoreda",
                "publication_year": 1962,
                "category": fiction,
                "created_by": user,
            },
        )
        Book.objects.get_or_create(
            isbn="9780132350884",
            defaults={
                "title": "Clean Code",
                "author": "Robert C. Martin",
                "publication_year": 2008,
                "category": tech,
                "created_by": user,
            },
        )

        self.stdout.write(self.style.SUCCESS("Dades inicials creades correctament."))
