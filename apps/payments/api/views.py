from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from apps.payments.api.serializers import PaymentSerializer
from apps.payments.models import Payment


class PaymentView(GenericAPIView):
    serializer_class = PaymentSerializer #tells which serializer to use

    def get(self, request, *args, **kwargs):
        payments = Payment.objects.all().order_by("-created_at") #Give me all the payment records in the database, -created by sorts from newest to oldest
        serializer = self.get_serializer(payments, many=True)      

        return Response({
            "message": "Payments retrieved successfully",
            "data": serializer.data,
        })
