from rest_framework import serializers
from django.contrib.auth.models import User
from apps.accounts.models import Role, UserProfile


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, style={'input_type': 'password'}, min_length=8)

    class Meta:
        model = User
        fields = ['username','email','password','first_name','last_name']

    def create(self, validated_data):
        print("UPDATED REGISTER SERIALIZER IS RUNNING")
        password = validated_data.pop('password')
        user = User.objects.create_user( password=password,**validated_data,) #hashes the password 
        UserProfile.objects.create(user=user,role=Role.MEMBER,)
        return user
