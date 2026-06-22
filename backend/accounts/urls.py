from django.urls import path
from .views import (
                    RegistrationView,
                    CurrentUserView, 
                    FarmerProfileUpdateView,
                    ExpertProfileUpdateView,
                    SupplierProfileUpdateView)
from rest_framework_simplejwt.views import (TokenObtainPairView, TokenRefreshView)

urlpatterns = [
    path(
        'register/',
        RegistrationView.as_view(),
        name='register'
    ),
    path(
        'login',
        TokenObtainPairView.as_view()
    ),
    path(
        'refresh/',
        TokenRefreshView.as_view()
    ),
    path(
        'me/',
        CurrentUserView.as_view(),
        name='current-user'
    ),
    path(
        'farmer-profile/',
        FarmerProfileUpdateView.as_view(),
        name='farmer-profile'
    ),
    path(
        'expert-profile/',
        ExpertProfileUpdateView.as_view(),
        name='expert-profile'
    ),
    path(
        'supplier-profile/',
        SupplierProfileUpdateView.as_view(),
        name='supplier-profile'
    ),

]




