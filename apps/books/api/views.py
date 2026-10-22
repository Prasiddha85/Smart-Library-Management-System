from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from apps.books.models import Book
from apps.books.api.serializer import BookSerializer
from django.shortcuts import get_object_or_404

class BookView(GenericAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get(self, request, *args, **kwargs):
        data = Book.objects.all()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data
        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message":"Books Created Successfully"
            })
        else:
            return Response(serializer.errors)

    def put(self,request, *args, **kwargs):
        id = request.GET.get('id')
        if not id:
            return Response({
                "message":"Please provide id in request parameter"
            },status.HTTP_400_BAD_REQUEST)
        data = get_object_or_404(Book, id=id)
        serialzier = self.get_serializer(data, data=request.data)
        if serialzier.is_valid():
            serialzier.save()
            return Response({
                "message":"Book Updated Successfully"
            })
        else:
            return Response(serialzier.errors, status.HTTP_400_BAD_REQUEST)



class UpdateBookView(GenericAPIView):
    queryset = Book
    serializer_class = BookSerializer

    def get(self, request, id):
        data = get_object_or_404(Book, id=id)
        serializer = self.get_serializer(data)
        return Response(serializer.data)

    def put(self,request,id):
        data = get_object_or_404(Book, id=id)
        serialzier = self.get_serializer(data, data=request.data)
        if serialzier.is_valid():
            serialzier.save()
            return Response({
                "message":"Book Updated Successfully"
            })
        else:
            return Response(serialzier.errors, status.HTTP_400_BAD_REQUEST)


    def delete(self, request, id):
        data = get_object_or_404(Book, id=id)
        data.delete()
        return Response({
            "message":"Book deleted successfully"
        },status.HTTP_204_NO_CONTENT)