from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
import requests
from django.conf import settings #from apps.payments.api.services import create_khalti_url
from rest_framework import status
from apps.payments.api.services import create_khalti_url #Calls the service function that sends the payment request to Khalti
from apps.payments.api.serializers import InitiatePaymentSerializer, PaymentSerializer
from apps.payments.models import Payment, PaymentStatus


class PaymentView(GenericAPIView):
    serializer_class = PaymentSerializer #tells which serializer to use

    def get(self, request, *args, **kwargs):
        payments = Payment.objects.all().order_by("-created_at") #Give me all the payment records in the database, -created by sorts from newest to oldest
        serializer = self.get_serializer(payments, many=True)      

        return Response({
            "message": "Payments retrieved successfully",
            "data": serializer.data,
        })




class InitiatePaymentView(GenericAPIView):
    serializer_class = InitiatePaymentSerializer #tells Django which serializer to use

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status.HTTP_400_BAD_REQUEST,
            )

        else:
            purchase = serializer.validated_data["purchase"] #Retrieve the validated purchase

            payment = Payment.objects.create(
                purchase=purchase,
                amount=int(purchase.amount * 100),
                currency="NPR",
                status=PaymentStatus.PENDING,
            )

            try: #it sends the initiation request to Khalti's API using the secret key from your Django settings
                khalti_response = create_khalti_url(
                    amount=payment.amount,
                    purchase_order_id=str(purchase.id),
                    purchase_order_name=str(purchase.book), #A readable name for the book being purchased
                    customer_name=purchase.customer_name,
                    customer_email=purchase.customer_email,
                    customer_phone=purchase.customer_phone,
                )

            except requests.RequestException:
                payment.status = PaymentStatus.FAILED
                payment.save(update_fields=["status"])

                return Response(
                    {"message": "Unable to initiate payment with Khalti."},
                    status.HTTP_502_BAD_GATEWAY,
                )

            payment.pidx = khalti_response["pidx"] #Stores Khalti's unique payment identifier in your pidx
            payment.status = PaymentStatus.INITIATED
            payment.save(update_fields=["pidx", "status"])

            return Response(
                {
                    "message": "Payment initiated successfully.",
                    "payment_id": payment.id,
                    "purchase_id": purchase.id,
                    "amount": payment.amount,
                    "currency": payment.currency,
                    "payment_url": khalti_response["payment_url"],
                },
                status.HTTP_200_OK,
            )
