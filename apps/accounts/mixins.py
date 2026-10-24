from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from apps.accounts.models import UserProfile, Role


class LibrarianRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = '/smart-library/accounts/login/'

    def test_func(self):
        return UserProfile.objects.filter(
            user=self.request.user,
            role__in=[Role.LIBRARIAN, Role.ADMIN]
        ).exists()