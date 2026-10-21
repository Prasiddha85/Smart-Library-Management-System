from django.db import models
from django.contrib.auth.models import User #imports Django's existing user model
# Create your models here.
class Role(models.TextChoices):
        ADMIN = 'ADMIN','admin'
        LIBRARIAN = 'LIBRARIAN', 'librarian'
        MEMBER = 'MEMBER', 'member'

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile',)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.MEMBER,)

    def __str__(self):
          return f'{self.user}-{self.role}'

    class Meta:
          db_table = 'accounts'
