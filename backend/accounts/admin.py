from django.contrib import admin
from .models import (User, FarmerProfile, ExpertProfile, SupplierProfile)

# Register your models here.
admin.site.register (User)
admin.site.register (FarmerProfile)
admin.site.register (ExpertProfile)
admin.site.register (SupplierProfile)