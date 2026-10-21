
from rest_framework import status 
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from apps.accounts.api.serializer import RegisterSerializer
from django.contrib.auth.models import User


class RegisterView(GenericAPIView):
    queryset=User.objects.all()
    serializer_class = RegisterSerializer #Tells this view which serializer to use by default
    permission_classes = [AllowAny]   #allows everyone to view

    def get(self, request, *args, **kwargs):
        return Response(
            {
                "message": "Registration API is working"
            },
        )

      
      
    def post(self, request, *args, **kwargs):   
        serializer = self.get_serializer(data=request.data)  #receives incoming data

        if serializer.is_valid(): #checking if the passwords match if the email format is correct or if the username already exists
            serializer.save()
            return Response(
                {
                    "message": "User Registered Successfully"
                },
                status=status.HTTP_201_CREATED #If saving works, it sends back a JSON response with a success message
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST #If validation fails (e.g., the password was too short), it catches it and sends back the error
        )

#unsafe method 
'''
 queryset=User
    serializer_class = RegisterSerializer #Tells this view which serializer to use by default
    permission_classes = [AllowAny]   #allows everyone to view

    def get(self, request, *args, **kwargs):
        data = User.objects.all()
        serializer = self.get_serializer(data, many=True)
        return Response(serializer.data)
'''