from django.urls import path
from . import views

urlpatterns = [
    path('', views.store_view, name='store'),
    path('catalog/', views.catalog_view, name='catalog'),
    path('compatibility/', views.compatibility_view, name='compatibility'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:product_id>/', views.update_cart, name='update_cart'),
    path('cart/', views.cart_view, name='cart_view'),
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/gateway/', views.process_gateway_payment, name='gateway_checkout'),
    path('success/', views.success_view, name='success'),
    path('cancel/', views.cancel_view, name='cancel'),
]
