from django.shortcuts import render
from apps.books.models import Book

def books(request):
    data = Book.objects.all()
    context = {"books": data}
    return render(request, 'books/books.html', context)