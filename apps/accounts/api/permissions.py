from rest_framework.permissions import BasePermission

class Admin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'ADMIN'
        )

class Librarian(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated #This checks whether the request comes from an authenticated user
            and hasattr(request.user, 'profile') #it checks whether the user has a profile
            and request.user.profile.role == 'LIBRARIAN' #If the user's role is LIBRARIAN, the condition returns True. If it is MEMBER, it returns False
        )


class Member(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'MEMBER'
        )
