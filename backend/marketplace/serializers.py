from rest_framework import serializers
from .models import (
    Category,
    ProduceListing,
    InputProduct,
    ProduceOrder,
    InputOrder
)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ProduceListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProduceListing
        fields = '__all__'
        read_only_fields = ['farmer']

class InputProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = InputProduct
        fields = '__all__'
        read_only_fields = ['supplier']

class ProduceOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProduceOrder
        fields = '__all__'
        read_only_fields = [
            'buyer',
            'total_price',
            'status'
            ]

class InputOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = InputOrder
        fields = '__all__'
        read_only_fields = [
            'farmer',
            'total_price',
            'status'
            ]
