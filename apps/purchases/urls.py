from django.urls import path
from apps.purchases.views import purchase_page

urlpatterns = [
    path("", purchase_page, name="purchase-page"),
]
