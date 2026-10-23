from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apps.purchases.api.serializers import PurchaseSerializer


class PurchaseView(GenericAPIView):
    serializer_class = PurchaseSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            purchase = serializer.save()

            return Response(
                {
                    "message": "Purchase created successfully",
                },
            )

        return Response(
            serializer.errors,
            status.HTTP_400_BAD_REQUEST,
        )
