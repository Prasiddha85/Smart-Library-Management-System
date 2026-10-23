
from django.contrib import admin
from .models import PaymentLog


@admin.register(PaymentLog)
class PaymentLogAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "transaction_id",
        "pidx",
        "amount",
        "currency",
        "status",
        "gateway_response",
        "verified_at",
        "created_at",
    )

    list_filter = ("status", "currency", "gateway_response")
    search_fields = ("transaction_id", "pidx")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)
