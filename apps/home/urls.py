from django.urls import path

from apps.home.views import dashboard,librarian_dashboard


urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path('librarian/', librarian_dashboard, name='librarian-dashboard'),
]