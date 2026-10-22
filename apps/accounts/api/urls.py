from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView
from apps.accounts.api.views import RegisterView

urlpatterns = [
    path("", RegisterView.as_view()),
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
]