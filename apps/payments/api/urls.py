
from django.urls import path
from apps.payments.api.views import InitiatePaymentView, PaymentView

urlpatterns = [
    path("", PaymentView.as_view(), name="payment-api"),
    path("initiate/",InitiatePaymentView.as_view(),name="initiate-payment",),
]
