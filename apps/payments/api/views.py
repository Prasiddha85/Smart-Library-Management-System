from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
import requests
from django.conf import settings #from apps.payments.api.services import create_khalti_url
from rest_framework import status
from apps.payments.api.services import create_khalti_url, verify_khalti_payment #Calls the service function that sends the payment request to Khalti
from apps.payments.api.serializers import InitiatePaymentSerializer, PaymentSerializer
from apps.payments.models import Payment, PaymentStatus
from apps.purchases.models import PurchaseStatus
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import redirect


class PaymentView(GenericAPIView):
    serializer_class = PaymentSerializer #tells which serializer to use
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        payments = Payment.objects.all().order_by("-created_at") #Give me all the payment records in the database, -created by sorts from newest to oldest
        serializer = self.get_serializer(payments, many=True)      

        return Response({
            "message": "Payments retrieved successfully",
            "data": serializer.data,
        })




class InitiatePaymentView(GenericAPIView):
    serializer_class = InitiatePaymentSerializer #tells Django which serializer to use
    permission_classes = [IsAuthenticated]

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




class VerifyPaymentView(GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        pidx = request.data.get("pidx") #request.data contains the data sent by the client.

        if not pidx:  #This checks whether the client provided a payment identifier.
            return Response(
                {"message": "Please provide pidx."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        else:
            try:  #This part searches your local database.                  
                payment = Payment.objects.get(pidx=pidx)
            except Payment.DoesNotExist:
                return Response(
                    {"message": "Payment not found."},
                    status.HTTP_404_NOT_FOUND,
                )

            if payment.status == PaymentStatus.COMPLETED:
                return Response(
                {"message": "Payment has already been verified."},
                status.HTTP_400_BAD_REQUEST,
    )

            try:
                result = verify_khalti_payment(payment.pidx)
            except requests.RequestException:
                return Response(
                    {"message": "Unable to verify payment with Khalti."},
                    status.HTTP_502_BAD_GATEWAY,
                )

            if result.get("status") != "Completed":
                return Response(
                    {
                        "message": "Payment has not been completed.",
                        "payment_status": result.get("status"),
                    },
                    status.HTTP_400_BAD_REQUEST,
                )

            if int(result.get("total_amount", 0))!= payment.amount: #payment.amount:
                return Response(
                    {"message": "Payment amount does not match."},
                    status.HTTP_400_BAD_REQUEST,
                )

            payment.status = PaymentStatus.COMPLETED
            payment.verified_at = timezone.now()
            payment.save(update_fields=["status", "verified_at"])

            purchase = payment.purchase
            purchase.status = PurchaseStatus.COMPLETED
            purchase.save(update_fields=["status"])

            return Response(
                {
                    "message": "Payment verified successfully.",
                    "payment_id": payment.id,
                    "purchase_id": purchase.id,
                    "payment_status": payment.status,
                    "purchase_status": purchase.status,
                },
                status.HTTP_200_OK,
            )


def khalti_callback(request):
    pidx = request.GET.get("pidx")
    my_purchases_url = "/smart-library/purchases/my_purchases/"

    if not pidx:
        return redirect(my_purchases_url)

    try:
        payment = Payment.objects.get(pidx=pidx)
        result = verify_khalti_payment(pidx)
        print("Khalti callback pidx:", pidx)
        print("Khalti lookup result:", result)
    except (Payment.DoesNotExist, requests.RequestException):
        return redirect(my_purchases_url)

    if result.get("status") != "Completed":
        return redirect(my_purchases_url)

    if int(result.get("total_amount", 0)) != payment.amount:
        return redirect(my_purchases_url)

    if payment.status != PaymentStatus.COMPLETED:
        payment.status = PaymentStatus.COMPLETED
        payment.verified_at = timezone.now()
        payment.save(update_fields=["status", "verified_at"])

        purchase = payment.purchase
        purchase.status = PurchaseStatus.COMPLETED
        purchase.save(update_fields=["status"])

    return redirect(my_purchases_url)