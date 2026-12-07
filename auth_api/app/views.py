from django.shortcuts import render

# Create your views here.
from django.db.migrations import serializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from .serializers import UserSerializer
from rest_framework_simplejwt.tokens import RefreshToken

class UserRegister(APIView):

    def post(self,request):

        serializer_instance=UserSerializer(data=request.data)

        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)

class jwt_logout(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):
        #request.data --refresh token
        refresh_token=request.data['refresh']
        if(not(refresh_token)):
            return Response({"message":"refresh toke is required"},status=status.HTTP_400_BAD_REQUEST)
        else:
            try:
                refresh=RefreshToken(refresh_token) #convert refresh token string into token object
                refresh.blacklist() #blacklisting refresh token
                print("try error")
                return Response({"message":"logout sucessfully"},status=status.HTTP_200_OK)
            except:
                print("except error")
                return Response({"message":"Invalid or expired refresh token"},status=status.HTTP_400_BAD_REQUEST)

class GetUser(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request):
        u=request.user
        serializer_instance=UserSerializer(u)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)
