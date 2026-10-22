
from django.urls import path
from apps.books.api.views import BookView, UpdateBookView

urlpatterns = [
    path('', BookView.as_view()),
    path('<int:id>/', UpdateBookView.as_view()),
]
