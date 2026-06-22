from rest_framework import serializers
from .models import Consultation


class ConsultationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = '__all__'
        read_only_fields = [
            'farmer',
            'response',
            'status',
        ]

class ExpertResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consultation
        fields = [
            'response',
              'status'
              ]