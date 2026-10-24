from datetime import datetime
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from apps.circulation.models import Circulation, Status
from apps.circulation.api.serializer import CirculationSerializer
from django.shortcuts import get_object_or_404
from apps.accounts.api.permissions import Admin, Librarian

class CirculationView(GenericAPIView):
    queryset = Circulation.objects.all()
    serializer_class = CirculationSerializer
    permission_classes = [Admin | Librarian]

    def get(self, request, *args, **kwargs):
        data = Circulation.objects.all()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)


    def post(self, request):
        data = request.data
        serializer = self.get_serializer(data=data)

        if serializer.is_valid():
            book=serializer.validated_data['book'] #gives all bookd field instead of just the id

            if book.available_copies<=0: #if copies is less then 0
                return Response(
                    {"message": "No copies of this book are available"},
                    status=status.HTTP_400_BAD_REQUEST #will say no copies available
                )

            else:
                serializer.save(issued_by=request.user)
                book.available_copies -= 1
                book.save(update_fields=['available_copies']) #it updates the field available copies
                return Response(
                    {
                        "message": "Book issued successfully",
                    },
                )
        
        else:
            return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
            )




class UpdateCirculationView(GenericAPIView):
    queryset = Circulation.objects.all() #this view can work with circulation records
    serializer_class = CirculationSerializer 
    permission_classes = [Admin | Librarian]

    def get(self, request, id):
        data = get_object_or_404(Circulation, id=id)
        serializer = self.get_serializer(data)
        return Response(serializer.data)


    def put(self,request,id):
        data = get_object_or_404(Circulation, id=id)
        serializer = self.get_serializer(data, data=request.data)
        if serializer.is_valid():
            serializer.save() #issued_by=librarian or admin hunxa 
            return Response({
                "message":"Circulation Updated Successfully"
            })
        else:
            return Response(serializer.errors,status.HTTP_400_BAD_REQUEST)


    def delete(self, request, id):
        data = get_object_or_404(Circulation, id=id)
        data.delete()
        return Response({
            "message":"Circulation deleted successfully"}
        )
    


class ReturnBookView(GenericAPIView):
    queryset = Circulation.objects.all()
    serializer_class = CirculationSerializer
    permission_classes = [Admin | Librarian]

    def post(self, request, id, *args, **kwargs):
        circulation = get_object_or_404(Circulation, id=id)

        if circulation.status != Status.ISSUED:
            return Response(
                {"message": "This book has already been returned"},
                status=status.HTTP_400_BAD_REQUEST
            )

        else:
            circulation.status = Status.RETURNED
            circulation.returned_at = datetime.now()
            circulation.save(
                update_fields=['status', 'returned_at']
            )
            circulation.book.available_copies += 1
            circulation.book.save(update_fields=['available_copies'])

            return Response(
                {"message": "Book returned successfully"},
            )
