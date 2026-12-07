from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('motherboard', 'Motherboards'),
        ('keyboard', 'Keyboards'),
        ('mouse', 'Mice'),
        ('ram', 'DDR5 RAM'),
        ('wifi', 'Wi-Fi Modules'),
        ('hardware', 'Hardware'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    sku = models.CharField(max_length=64, blank=True, default='')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, blank=True, default='hardware')
    badge = models.CharField(max_length=120, blank=True, default='')
    catalog_badge = models.CharField(max_length=120, blank=True, default='')
    spec_summary = models.CharField(max_length=255, blank=True, default='')
    specs_json = models.JSONField(default=dict, blank=True)
    static_image = models.CharField(max_length=200, blank=True, default='')
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('PAID', 'Paid'),
        ('FAILED', 'Failed'),
        ('PENDING', 'Pending'),
    ]

    order_number = models.CharField(max_length=32, unique=True)
    transaction_id = models.CharField(max_length=64)
    customer_name = models.CharField(max_length=120, blank=True, default='')
    customer_email = models.EmailField(blank=True, default='')
    payment_method = models.CharField(max_length=40, default='test_card')
    card_last4 = models.CharField(max_length=4, blank=True, default='')
    promo_code = models.CharField(max_length=32, blank=True, default='')
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PAID')
    items_json = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_number} ({self.status})"
