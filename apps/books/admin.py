
from django.contrib import admin
from .models import Book, Author, Category, Publisher


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'isbn',
        'publisher',
        'publication_year',
        'price',
        'total_copies',
        'available_copies',
    )

    list_filter = (
        'category',
        'publisher',
        'publication_year',
        'language',
    )

    search_fields = ('title', 'isbn', 'authors__name')
    filter_horizontal = ('authors', 'category')

    fields = (
        'title',
        'isbn',
        'authors',
        'category',
        'publisher',
        'publication_year',
        'description',
        'cover_image',
        'language',
        'price',
        'total_copies',
        'available_copies',
    )
