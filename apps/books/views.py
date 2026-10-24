from django.shortcuts import render
from apps.books.models import Book
from django.views.generic.edit import CreateView, UpdateView, DeleteView 
from django.views.generic.list import ListView
from apps.books.forms import BookForm
from apps.accounts.mixins import LibrarianRequiredMixin

def books(request):
    data = Book.objects.all()
    context = {"books": data}
    return render(request, 'books/books.html', context)


class BookLibrarianView(LibrarianRequiredMixin, ListView):
    model = Book
    template_name = "books/book_librarian.html"
    context_object_name = "books"

class BookCreateView(LibrarianRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = "books/create.html"
    success_url = "/smart-library/books/manage"


class BookUpdateView(LibrarianRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = "books/update.html"
    success_url = "/smart-library/books/manage"


class BookDeleteView(LibrarianRequiredMixin, DeleteView):
    model = Book
    template_name = "books/delete.html"
    success_url = "/smart-library/books/manage"