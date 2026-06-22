from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import ( IsAuthenticated )
from .models import (
    ProduceListing,
    InputProduct,
    ProduceOrder,
    InputOrder
)
from .serializers import (
    ProduceListingSerializer,
    InputProductSerializer,
    ProduceOrderSerializer,
    InputOrderSerializer
)
from .permissions import (
    IsFarmer,
    IsSupplier,
    IsBuyer
)
from rest_framework.permissions import AllowAny
from rest_framework.filters import SearchFilter
from notifications.utils import(create_notification)

# Create your views here.
class ProduceCreateView(generics.CreateAPIView):
    queryset = ProduceListing.objects.all()
    serializer_class = ProduceListingSerializer
    permission_classes = [IsAuthenticated, IsFarmer]

    def perform_create(self, serializer):
        serializer.save(farmer=self.request.user)

class InputProductCreateView(generics.CreateAPIView):
    queryset = InputProduct.objects.all()
    serializer_class = InputProductSerializer
    permission_classes = [IsAuthenticated, IsSupplier]

    def perform_create(self, serializer):
        serializer.save(supplier=self.request.user)

class ProduceListView(generics.ListAPIView):
    queryset = ProduceListing.objects.all()
    serializer_class = ProduceListingSerializer
    permission_classes = [AllowAny]
    filter_backends = [
        SearchFilter
    ]
    search_fields = [
        'name', 
        'description'
        ]

class InputProductListView(generics.ListAPIView):
    queryset = InputProduct.objects.all()
    serializer_class = InputProductSerializer
    permission_classes= [AllowAny]

class ProduceDetailView(generics.RetrieveAPIView):
    queryset = ProduceListing.objects.all()
    serializer_class = ProduceListingSerializer
    permission_classes = [AllowAny]


class InputProductDetailView(generics.RetrieveAPIView):
    queryset = InputProduct.objects.all()
    serializer_class = InputProductSerializer
    permission_classes = [AllowAny]

class CreateProduceOrderView(generics.CreateAPIView):

    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [IsAuthenticated, IsBuyer]

    def perform_create(self, serializer):
        produce = serializer.validated_data['produce']
        quantity = serializer.validated_data['quantity']
        total = produce.price * quantity
        serializer.save(
            buyer=self.request.user,
            total_price=total
            )
    def perform_create(
            self,
            serializer
    ):
        produce = serializer.validated_data['produce']
        quantity = serializer.validated_data['quantity']
        total = produce.price*quantity
        order = serializer.save(
            buyer=self.request.user,
            total_price=total
        )
        create_notification(
            user=produce.farmer,
            title="new Produce Order",
            message=f"You received an order for {produce.title}"
        )
        
        
class CreateInputOrderView(generics.CreateAPIView):

    queryset = InputOrder.objects.all()
    serializer_class = InputOrderSerializer
    permission_classes = [
        IsAuthenticated,
                           IsFarmer]

    def perform_create(self, serializer):
        input_product = serializer.validated_data['input_product']
        quantity = serializer.validated_data['quantity']
        total = input_product.price * quantity
    
        order =serializer.save(
        farmer=self.request.user,
        total_price=total
        )
        create_notification(
            user=input_product.supplier,
            title="New Input Order",
            message=f"You Received an order for "
        )
   
class MyProduceOrdersView(generics.ListAPIView):
    serializer_class = ProduceOrderSerializer
    permission_classes = [
        IsAuthenticated, 
        IsBuyer]

    def get_queryset(self):
        return ProduceOrder.objects.filter(
            buyer=self.request.user
            )
    
class MyInputOrdersView(generics.ListAPIView):
    serializer_class = InputOrderSerializer
    permission_classes = [
        IsAuthenticated, 
        IsFarmer]

    def get_queryset(self):
        return InputOrder.objects.filter(
            farmer=self.request.user
            )
    
class FarmerReceivedOrdersView(generics.ListAPIView):
    serializer_class = ProduceOrderSerializer
    permission_classes = [
        IsAuthenticated, 
        IsFarmer]

    def get_queryset(self):
        return ProduceOrder.objects.filter(
            produce__farmer=self.request.user
            )
    
class SupplierReceivedOrdersView(generics.ListAPIView):
    serializer_class = InputOrderSerializer
    permission_classes = [
        IsAuthenticated, 
        IsSupplier]

    def get_queryset(self):
        return InputOrder.objects.filter(
            input_product__supplier=self.request.user
            )
    
class ProduceOrderStatusView(generics.UpdateAPIView):
    queryset = ProduceOrder.objects.all()
    serializer_class = ProduceOrderSerializer
    permission_classes = [
        IsAuthenticated,
          IsFarmer]

class InputOrderStatusView(generics.UpdateAPIView):
    queryset = InputOrder.objects.all()
    serializer_class = InputOrderSerializer
    permission_classes = [
        IsAuthenticated,
          IsSupplier]