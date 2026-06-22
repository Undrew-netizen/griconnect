from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    USER_TYPES = (
        ('farmer', 'Farmer'),
        ('buyer', 'Buyer'),
        ('supplier', 'Supplier'),
        ('expert', 'Expert'),
    )
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPES
    )
    phone = models.CharField(
        max_length=15,
        unique=True
    )
    profile_image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    def __str__(self):
        return self.username

class FarmerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )
    farm_name = models.CharField(
        max_length=100
    )
    county = models.CharField(max_length=100)
    farm_size = models.DecimalField(max_digits=10, decimal_places=2)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.farm_name
    
class ExpertProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )
    specialization = models.CharField(max_length=100)
    experience_years = models.IntegerField()
    certificate = models.FileField(upload_to='certificates/', blank=True, null=True)
    def __str__(self):
        return self.user.username
    
class SupplierProfile(models.Model):
    user =models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )
    business_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    def __str__(self):
        return self.business_name