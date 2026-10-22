
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from apps.circulation.models import Reservation
from apps.circulation.api.serializer import ReservationSerializer


class ReservationView(GenericAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def get(self, request, *args, **kwargs):
        data = Reservation.objects.all()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Book reserved successfully"},
            )

        return Response(
            serializer.errors,
            status.HTTP_400_BAD_REQUEST
        )


class UpdateReservationView(GenericAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def get(self, request, id):
        reservation = get_object_or_404(Reservation, id=id)
        serializer = self.get_serializer(reservation)
        return Response(serializer.data)


    def put(self, request, id):
        reservation = get_object_or_404(Reservation, id=id)
        serializer = self.get_serializer(reservation,data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Reservation updated successfully"})

        else:
            return Response(serializer.errors,status.HTTP_400_BAD_REQUEST)



    def delete(self, request, id):
        reservation = get_object_or_404(Reservation, id=id)
        reservation.delete()
        return Response({"message": "Reservation deleted successfully"})
