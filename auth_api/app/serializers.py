from rest_framework import serializers
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):

    password=serializers.CharField(write_only=True)  # write_only <--- the user can send the password to server,
                                                     #                 but the server will not send the password back
    class Meta:
        model=User
        fields=['id','username','password','email']
        write_only=[]
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)