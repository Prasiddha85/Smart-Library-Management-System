from django.urls import path

from apps.home.views import dashboard,librarian_dashboard,books


urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('librarian/', librarian_dashboard, name='librarian_dashboard'),
    path('books/', books, name='books'),
]