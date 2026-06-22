from urllib import response
from rest_framework import generics
from django.shortcuts import render
from accounts.models import ExpertProfile, FarmerProfile, SupplierProfile
from accounts.serializers import ExpertProfileSerializers, FarmerProfileSerializers, RegisterSerializer, SuplierProfileSerializers,UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


# Create your views here 

class RegistrationView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    



class FarmerProfileUpdateView(generics.RetrieveUpdateAPIView):
    
    serializer_class = FarmerProfileSerializers
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return FarmerProfile.objects.get(user=self.request.user)
    
class ExpertProfileUpdateView(generics.RetrieveUpdateAPIView):
    
    serializer_class = ExpertProfileSerializers
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return ExpertProfile.objects.get(user=self.request.user)

class SupplierProfileUpdateView(generics.RetrieveUpdateAPIView):
    
    serializer_class = SuplierProfileSerializers
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return SupplierProfile.objects.get(user=self.request.user)        