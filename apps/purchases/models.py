from django.db import models
from django.contrib.auth.models import User

class PurchaseStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    COMPLETED = "Completed", "Completed"
    CANCELLED = "Cancelled", "Cancelled"


class Purchase(models.Model):
    user = models.ForeignKey(User,on_delete=models.PROTECT,null=True,blank=True)
    book = models.ForeignKey("books.Book",on_delete=models.CASCADE,related_name="purchases")
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=20, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20,choices=PurchaseStatus.choices,default=PurchaseStatus.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Purchase {self.id} - {self.status}"

    class Meta:
        db_table='purchase'