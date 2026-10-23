
from django.urls import path

from apps.accounts.views import MemberListView,MemberCreateView,MemberUpdateView,MemberDeleteView, MembershipPlansView
from django.contrib.auth.views import LoginView

urlpatterns = [
    path('member', MemberListView.as_view(), name='member-list'),
    path('create', MemberCreateView.as_view(), name='member-create'),
    path('<int:pk>/edit/', MemberUpdateView.as_view(), name='member-update'),
    path('<int:pk>/delete/', MemberDeleteView.as_view(), name='member-delete'),
    path('membership-plans/',MembershipPlansView.as_view(),name='membership-plans'),
    path("login/",LoginView.as_view(template_name="accounts/login.html"),name="login",),
]
