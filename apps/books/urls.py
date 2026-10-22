from django.urls import path
from apps.books.views import books

urlpatterns=[
    path('books/', books, name='books')
]