
from django.urls import path

from apps.purchases.api.views import PurchaseView


urlpatterns = [
    path("", PurchaseView.as_view(), name="purchase-api"),
]
