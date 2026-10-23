from rest_framework import serializers
from apps.payments.models import Payment


class PaymentLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "id",
            "transaction_id",
            "amount",
            "currency",
            "status",
            "pidx",
            "gateway_response",
            "verified_at",
            "created_at",
        ]
        read_only_fields = fields
