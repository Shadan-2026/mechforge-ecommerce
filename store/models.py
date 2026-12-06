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
