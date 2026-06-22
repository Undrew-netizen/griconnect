from django.db import models
from django.conf import settings

# Create your models here.
User = settings.AUTH_USER_MODEL

class Consultation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]

    Farmer =models.ForeignKey(
        User,
        on_delete= models.CASCADE,
        related_name= 'consultation_requested'
    )
    expert = models.ForeignKey(
        User,
        on_delete = models.CASCADE,
        related_name= 'consultations_received'
    )
    title = models.CharField(
        max_length=255
    )
    description =models.TextField()
    response = models.TextField(
        blank=True,
        null=True
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default= 'pending'
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now_add = True
    )
    def __str__(self):
        return self.title