from rest_framework import permissions 


class IsFarmer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_type == 'farmer'
    
class IsSupplier(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_type == 'supplier'

class IsBuyer(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_type == 'buyer'
    
class IsExpert(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.user_type == 'expert'