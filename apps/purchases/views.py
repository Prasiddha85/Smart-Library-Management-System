from django.shortcuts import render, get_object_or_404

from apps.books.models import Book


def purchase_page(request):
    book_id = request.GET.get("book_id")

    book = get_object_or_404(Book, id=book_id)

    return render(request, "purchases.html", {
        "book": book,
    })
