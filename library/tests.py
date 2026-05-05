from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Book, Category


class ApiEndpointTests(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Novel.la", description="Narrativa de ficcio")
        self.user = User.objects.create_user(
            username="alumne",
            email="alumne@example.com",
            password="Password123!",
        )
        Book.objects.create(
            title="La placa del diamant",
            author="Merce Rodoreda",
            isbn="9788473292000",
            publication_year=1962,
            category=self.category,
            created_by=self.user,
        )

    def test_public_endpoints_are_accessible(self):
        categories_response = self.client.get(reverse("category-list"))
        books_response = self.client.get(reverse("book-list-create"))

        self.assertEqual(categories_response.status_code, status.HTTP_200_OK)
        self.assertEqual(books_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(categories_response.data), 1)
        self.assertEqual(len(books_response.data), 1)

    def test_register_and_login_return_token(self):
        register_response = self.client.post(
            reverse("register"),
            {
                "username": "nova",
                "email": "nova@example.com",
                "password": "Password123!",
            },
            format="json",
        )
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)

        login_response = self.client.post(
            reverse("login"),
            {"username": "nova", "password": "Password123!"},
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn("access", login_response.data)

    def test_private_book_creation_requires_bearer_token(self):
        payload = {
            "title": "Tirant lo Blanc",
            "author": "Joanot Martorell",
            "isbn": "9788476600079",
            "publication_year": 1490,
            "category": self.category.id,
        }

        denied_response = self.client.post(reverse("book-list-create"), payload, format="json")
        self.assertEqual(denied_response.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.user)
        created_response = self.client.post(reverse("book-list-create"), payload, format="json")
        self.assertEqual(created_response.status_code, status.HTTP_201_CREATED)

    def test_private_review_creation_requires_bearer_token(self):
        book = Book.objects.first()
        payload = {"book": book.id, "rating": 5, "comment": "Molt recomanable."}

        denied_response = self.client.post(reverse("review-create"), payload, format="json")
        self.assertEqual(denied_response.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.user)
        created_response = self.client.post(reverse("review-create"), payload, format="json")
        self.assertEqual(created_response.status_code, status.HTTP_201_CREATED)
