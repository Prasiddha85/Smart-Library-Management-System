from django.urls import path
from apps.books.views import BookCreateView, BookDeleteView, BookLibrarianView, BookUpdateView, books


urlpatterns = [
    path("", books, name="books"),
    path("manage", BookLibrarianView.as_view(), name="book-librarian"),
    path("create", BookCreateView.as_view(), name="book-create"),
    path("<int:pk>/update/", BookUpdateView.as_view(), name="book-update"),
    path("<int:pk>/delete/", BookDeleteView.as_view(), name="book-delete"),
]
