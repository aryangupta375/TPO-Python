from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.
class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Coffee', 'Coffee'),
        ('Tea', 'Tea'),
        ('Cold Drinks', 'Cold Drinks'),
        ('Snacks', 'Snacks'),
        ('Desserts', 'Desserts'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Preparing', 'Preparing'),
        ('Completed', 'Completed'),
    ]

    customer_name = models.CharField(max_length=100)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField(validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Order " + str(self.id) + " - " + self.customer_name