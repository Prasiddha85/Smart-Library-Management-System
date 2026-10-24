
from django.db import models


class PaymentStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    INITIATED = "Initiated", "Initiated"
    COMPLETED = "Completed", "Completed"
    FAILED = "Failed", "Failed"
    EXPIRED = "Expired", "Expired"
    REFUNDED = "Refunded", "Refunded"


class Payment(models.Model):
    purchase = models.ForeignKey("purchases.Purchase",on_delete=models.CASCADE,null=True,blank=True,)
    transaction_id = models.CharField(max_length=100, blank=True)
    amount = models.PositiveIntegerField()
    currency = models.CharField(max_length=10, default="NPR")
    status = models.CharField(max_length=20,choices=PaymentStatus.choices,default=PaymentStatus.PENDING)
    pidx = models.CharField(max_length=100, blank=True)
    gateway_response = models.CharField(max_length=20, default="KhSalti")
    verified_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "payment"

    def __str__(self):
        return f"Payment {self.id} - {self.status}"
