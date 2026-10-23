from rest_framework import serializers

from apps.books.models import Book
from apps.purchases.models import Purchase


class PurchaseSerializer(serializers.ModelSerializer):
    book = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all()
    )

    class Meta:
        model = Purchase
        fields = [
            "id",
            "book",
            "customer_name",
            "customer_email",
            "customer_phone",
            "amount",
            "status",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "amount",
            "status",
            "created_at",
        ]

    def create(self, validated_data):
        book = validated_data["book"]
        validated_data["amount"] = book.price

        return Purchase.objects.create(**validated_data)
