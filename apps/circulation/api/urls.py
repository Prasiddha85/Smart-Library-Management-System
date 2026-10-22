from django.urls import path

from apps.circulation.api.views import CirculationView, UpdateCirculationView, ReturnBookView
from apps.circulation.api.renewal_views import RenewBookView
from apps.circulation.api.reservation_views import ReservationView, UpdateReservationView

urlpatterns=[
    path('',CirculationView.as_view()),
    path('<int:id>',UpdateCirculationView.as_view()),
    path('<int:id>/return',ReturnBookView.as_view()),
    path('<int:id>/renewal',RenewBookView.as_view()),
    path('reservation',ReservationView.as_view()),
    path('<int:id>/reservation',UpdateReservationView.as_view()),
]