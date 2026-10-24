
from django.urls import path

from apps.circulation.views import CirculationListView,CirculationCreateView,CirculationDeleteView, MyBorrowedBooksView,ReservationListView,ReservationCreateView,ReservationDeleteView,return_book

urlpatterns = [
    path("", CirculationListView.as_view(), name="circulation-list"),
    path("create/", CirculationCreateView.as_view(), name="circulation-create"),
    path("delete/<int:pk>/", CirculationDeleteView.as_view(), name="circulation-delete"),
    path("return/<int:pk>/", return_book, name="circulation-return"),
    path("reservation/", ReservationListView.as_view(), name="reservation-list"),
    path("reservation/create/", ReservationCreateView.as_view(), name="reservation-create"),
    path("reservation/delete/<int:pk>/", ReservationDeleteView.as_view(), name="reservation-delete"),
    path('my-borrowed-books/',MyBorrowedBooksView.as_view(),name='my-borrowed-books'),
]
