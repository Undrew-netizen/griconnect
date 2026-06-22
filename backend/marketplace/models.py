from django.db import models
from django.conf import settings

# Create your models here.
USER = settings.AUTH_USER_MODEL
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name
    

class ProduceListing(models.Model):
    farmer = models.ForeignKey(USER, 
                               on_delete=models.CASCADE,
                               related_name='produce_listings')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='produce_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    available = models.BooleanField(default=True)
    def __str__(self):
        return self.title
    
class InputProduct(models.Model):
    supplier = models.ForeignKey(USER,
                                    on_delete=models.CASCADE,
                                    related_name='input_products')
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL,
          null=True
          )
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(
        max_digits=12, 
        decimal_places=2)
    image = models.ImageField(
        upload_to='input_product_images/',
          null=True, 
          blank=True
          )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class ProduceOrder(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('delivered', 'Delivered')
    )

    produce = models.ForeignKey(
        ProduceListing,
          on_delete=models.CASCADE,
            related_name='orders'
            )
    buyer = models.ForeignKey(
        USER,
          on_delete=models.CASCADE,
            related_name='produce_orders'
            )
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(
        max_digits=12,
          decimal_places=2
          )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES,
          default='pending'
          )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #(self.id)"

class InputOrder(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('delivered', 'Delivered')
    )

    input_product = models.ForeignKey(
        InputProduct,
          on_delete=models.CASCADE,
            related_name='orders'
            )
    buyer = models.ForeignKey(
        USER,
          on_delete=models.CASCADE,
            related_name='input_orders'
            )
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(
        max_digits=12,
          decimal_places=2
          )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES,
          default='pending'
          )
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order #{self.id}"