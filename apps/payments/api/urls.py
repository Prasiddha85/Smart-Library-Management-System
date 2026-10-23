
from django.urls import path
from apps.payments.api.views import PaymentView

urlpatterns = [
    path("", PaymentView.as_view(), name="payment-api"),
]
