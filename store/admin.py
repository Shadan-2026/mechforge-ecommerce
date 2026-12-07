from django.contrib import admin
from .models import Order, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'category', 'price', 'in_stock')
    list_filter = ('category', 'in_stock')
    search_fields = ('name', 'sku', 'description')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer_name', 'payment_method', 'total', 'status', 'created_at')
    list_filter = ('status', 'payment_method')
    search_fields = ('order_number', 'transaction_id', 'customer_email', 'customer_name')
    readonly_fields = ('created_at',)
