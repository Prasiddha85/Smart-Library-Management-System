from django.urls import path

from apps.accounts.api.views import RegisterView

urlpatterns = [
    path("", RegisterView.as_view()),
]