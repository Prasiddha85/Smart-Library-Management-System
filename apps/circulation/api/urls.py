from django.urls import path

from apps.circulation.api.views import CirculationView, UpdateCirculationView, ReturnBookView

urlpatterns=[
    path('',CirculationView.as_view()),
    path('<int:id>',UpdateCirculationView.as_view()),
    path('<int:id>/return',ReturnBookView.as_view()),
]