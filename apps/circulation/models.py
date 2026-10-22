
from django.db import models
from django.contrib.auth.models import User
from apps.books.models import Book

class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE','available'
        ISSUED = 'ISSUED', 'issued'
        RESERVED = 'RESERVED','reserved'
        RETURNED = 'RETURNED', 'returned'
        LOST = 'LOST', 'lost'
        OVERDUE = 'OVERDUE','overdue'


class Circulation(models.Model):
    member = models.ForeignKey(User,on_delete=models.CASCADE,related_name='circulation_member')
    book = models.ForeignKey(Book,on_delete=models.CASCADE,related_name='circulatiion_book')
    issued_by = models.ForeignKey(User,on_delete=models.CASCADE,related_name='circulation_issued')
    issued_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField()
    returned_at = models.DateTimeField(null=True,blank=True)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.AVAILABLE)
    renewal_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.member.username} - {self.book.title}"

    class Meta:
        db_table = 'circulation'


class Reservation(models.Model):
    member = models.ForeignKey(User,on_delete=models.CASCADE,related_name='reservations')
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    reserved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.member.username} - {self.book.title}"

    class Meta:
        db_table='reservation'