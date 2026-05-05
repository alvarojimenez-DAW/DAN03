from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import BookListCreateView, CategoryListView, ProfileView, RegisterView, ReviewCreateView

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/profile/", ProfileView.as_view(), name="profile"),
    path("categories/", CategoryListView.as_view(), name="category-list"),
    path("books/", BookListCreateView.as_view(), name="book-list-create"),
    path("reviews/", ReviewCreateView.as_view(), name="review-create"),
]
