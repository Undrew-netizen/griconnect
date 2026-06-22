from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Consultation
from .serializers import ConsultationSerializer, ExpertResponseSerializer
from marketplace.permissions import IsExpert, IsFarmer
from accounts.models import User
from accounts.serializers import UserSerializer
from notifications.utils import (create_notification)

# Create your views here.
class CreateConsultationView(generics.CreateAPIView):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationSerializer
    permission_classes = [
        IsAuthenticated,
          IsFarmer
          ]

    def perform_create(self, serializer):
        serializer.save(farmer=self.request.user)

        consultation = serializer.save(farmer=self.request.user)
        create_notification(
            user=consultation.expert,
            title="New Consultation request",
            message=consultation.title
        )

class MyConsultationsView(generics.ListAPIView):
    serializer_class = ConsultationSerializer
    permission_classes = [
        IsAuthenticated,
          IsFarmer
          ]

    def get_queryset(self):
        return Consultation.objects.filter(farmer=self.request.user)
    
class ExpertConsultationsView(generics.ListAPIView):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationSerializer
    permission_classes = [
        IsAuthenticated,
          IsExpert
          ]
    def get_queryset(self):
        return Consultation.objects.filter(expert=self.request.user)
    
class RespondConsultationView(generics.UpdateAPIView):
    queryset = Consultation.objects.all()
    serializer_class = ExpertResponseSerializer
    permission_classes = [
        IsAuthenticated,
          IsExpert
          ]
    def perform_update(
            self,
            serializer
      ):
        consultation = serializer.save()
        create_notification(
            user=consultation.farmer,
            title="consultation Updated",
            message=f"Expert responded to : {consultation.title}"
        )
    
class ExpertListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [
        IsAuthenticated
          ]
    def get_queryset(self):
        return User.objects.filter(user_type='expert')