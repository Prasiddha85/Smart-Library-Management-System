from rest_framework import serializers
from apps.payments.models import Payment
from apps.purchases.models import Purchase


class PaymentSerializer(serializers.ModelSerializer):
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

class InitiatePaymentSerializer(serializers.Serializer):
    purchase_id = serializers.PrimaryKeyRelatedField(
        queryset=Purchase.objects.all(),
        source="purchase",
    )