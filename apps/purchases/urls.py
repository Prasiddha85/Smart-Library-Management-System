from django.urls import path
from apps.purchases.views import purchase_page, purchases_list

urlpatterns = [
    path("", purchase_page, name="purchase-page"),
    path("purchase-list",purchases_list,name="purchase-list")

]
