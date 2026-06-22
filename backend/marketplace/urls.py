from django.urls import path
from .views import (
    InputProductDetailView,
    ProduceCreateView,
    InputProductCreateView,
    ProduceDetailView,
    ProduceListView,
    InputProductListView,
    MyProduceOrdersView,
    MyInputOrdersView,
    FarmerReceivedOrdersView,
    SupplierReceivedOrdersView,
    ProduceOrderStatusView,
    InputOrderStatusView,
    CreateInputOrderView,
    CreateProduceOrderView

)

urlpatterns = [
    path('produce/create/', ProduceCreateView.as_view(), name='produce-create'),
    path('input-product/create/', InputProductCreateView.as_view(), name='input-product-create'),
    path('produce/', ProduceListView.as_view(), name='produce-list'),
    path('inputs/', InputProductListView.as_view(), name='input-list'),
    path('produce/<int:pk>/', ProduceDetailView.as_view(), name='produce-detail'),
    path('input-product/<int:pk>/', InputProductDetailView.as_view(), name='input-product-detail'),
    path('orders/produce/', MyProduceOrdersView.as_view(), name='my-produce-orders'),
    path('orders/inputs/', MyInputOrdersView.as_view(), name='my-input-orders'),
    path('orders/received/produce/', FarmerReceivedOrdersView.as_view(), name='farmer-received-orders'),
    path('orders/received/inputs/', SupplierReceivedOrdersView.as_view(), name='supplier-received-orders'),
    path('orders/produce/<int:pk>/status/', ProduceOrderStatusView.as_view(), name='produce-order-status'),
    path('orders/inputs/<int:pk>/status/', InputOrderStatusView.as_view(), name='input-order-status'),
    path('orders/produce/create/', CreateProduceOrderView.as_view(), name='create-produce-order'),
    path('orders/inputs/create/', CreateInputOrderView.as_view(), name='create-input-order'),
]