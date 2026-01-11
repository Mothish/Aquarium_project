from django.db import models
from django.utils import timezone

# Category choices for products
CATEGORY_CHOICES = [
    ('Fish', 'Fish'),
    ('Plants', 'Plants'),
    ('Food', 'Food'),
    ('Accessories', 'Accessories'),
    
]

class Product(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    description = models.TextField(default='No description')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        # Display both name and category in admin and other interfaces
        return f"{self.name} ({self.category})"
