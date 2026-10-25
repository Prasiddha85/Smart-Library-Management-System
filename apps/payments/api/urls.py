
from django.urls import path
from apps.payments.api.views import InitiatePaymentView, PaymentView, VerifyPaymentView, khalti_callback

urlpatterns = [
    path("", PaymentView.as_view(), name="payment-api"),
    path("initiate/",InitiatePaymentView.as_view(),name="initiate-payment",),
    path("verify/", VerifyPaymentView.as_view(), name="verify-payment"),
    path("callback/", khalti_callback, name="khalti-callback"),
]
