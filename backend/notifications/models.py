from django.db import models
from django.conf import settings
from accounts.models import User

# Create your models here.
USER = settings.AUTH_USER_MODEL

class Notification(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    title = models.CharField(
        max_length=255
    )
    message = models.TextField()
    is_read = models.BooleanField(
        default=False
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return self.title

