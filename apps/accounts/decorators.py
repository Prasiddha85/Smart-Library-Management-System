from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from apps.accounts.models import UserProfile


def librarian_required(view_func):
    @login_required(login_url='/smart-library/accounts/login')
    def wrapper(request, *args, **kwargs):
        if not UserProfile.objects.filter(user=request.user).exists():
            raise PermissionDenied

        else:
            role = request.user.profile.role

        if role not in ['LIBRARIAN', 'ADMIN']:
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper