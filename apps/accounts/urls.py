
from django.urls import path

from apps.accounts.views import (MemberListView,MemberCreateView,MemberUpdateView,MemberDeleteView,)

urlpatterns = [
    path('member', MemberListView.as_view(), name='member-list'),
    path('create', MemberCreateView.as_view(), name='member-create'),
    path('<int:pk>/edit/', MemberUpdateView.as_view(), name='member-update'),
    path('<int:pk>/delete/', MemberDeleteView.as_view(), name='member-delete'),
]
