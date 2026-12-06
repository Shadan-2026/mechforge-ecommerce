from decimal import Decimal
try:
    import stripe
except ImportError:
    stripe = None
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.cache import never_cache
from .models import Product

if stripe is not None:
    stripe.api_key = settings.STRIPE_SECRET_KEY


def _get_cart_summary(request):
    cart = request.session.get('cart', {})
    product_ids = []
    for pid in cart.keys():
        try:
            product_ids.append(int(pid))
        except (TypeError, ValueError):
            continue

    products_by_id = Product.objects.in_bulk(product_ids)
    cart_items = []
    cart_total = Decimal('0.00')
    cart_count = 0

    for pid_str, quantity in list(cart.items()):
        try:
            pid = int(pid_str)
            qty = int(quantity)
        except (TypeError, ValueError):
            continue
        product = products_by_id.get(pid)
        if not product or qty <= 0:
            continue
        row_total = product.price * qty
        cart_total += row_total
        cart_count += qty
        cart_items.append({
            'product': product,
            'quantity': qty,
            'total_price': row_total,
        })

    return cart_items, cart_total, cart_count


@never_cache
def store_view(request):
    products = Product.objects.all().order_by('id')
    _, cart_total, cart_count = _get_cart_summary(request)
    featured_product = products.filter(category='motherboard').first() or products.first()
    return render(request, 'store/store.html', {
        'products': products,
        'featured_product': featured_product,
        'cart_count': cart_count,
        'cart_total': cart_total,
        'active_nav': 'builds',
    })


@never_cache
def catalog_view(request):
    products = Product.objects.all().order_by('id')
    _, cart_total, cart_count = _get_cart_summary(request)
    initial_q = request.GET.get('q', '').strip()
    initial_cat = request.GET.get('cat', 'all').strip() or 'all'
    active_nav = 'peripherals' if initial_cat in ('keyboard', 'mouse') else 'components'
    return render(request, 'store/catalog.html', {
        'products': products,
        'cart_count': cart_count,
        'cart_total': cart_total,
        'initial_q': initial_q,
        'initial_cat': initial_cat,
        'active_nav': active_nav,
    })


@never_cache
def compatibility_view(request):
    flagship = Product.objects.filter(category='motherboard').order_by('id').first() or Product.objects.order_by('id').first()
    if flagship:
        return redirect('product_detail', product_id=flagship.id)
    return redirect('catalog')


@never_cache
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    _, cart_total, cart_count = _get_cart_summary(request)
    return render(request, 'store/product.html', {
        'product': product,
        'cart_count': cart_count,
        'cart_total': cart_total,
        'active_nav': 'compatibility',
    })


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    pid = str(product.id)
    cart = request.session.get('cart', {})

    try:
        qty_to_add = max(1, int(request.POST.get('quantity', 1)))
    except (TypeError, ValueError):
        qty_to_add = 1

    cart[pid] = int(cart.get(pid, 0)) + qty_to_add
    request.session['cart'] = cart
    request.session.modified = True

    if request.headers.get('X-Requested-With') == 'fetch':
        _, cart_total, cart_count = _get_cart_summary(request)
        return JsonResponse({
            'ok': True,
            'product_name': product.name,
            'cart_count': cart_count,
            'cart_total': float(cart_total),
        })

    next_url = request.POST.get('next')
    if next_url and next_url.startswith('/'):
        return redirect(next_url)
    return redirect('cart_view')


def update_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    pid = str(product.id)
    cart = request.session.get('cart', {})
    action = request.POST.get('action', '')

    if action == 'inc':
        cart[pid] = int(cart.get(pid, 0)) + 1
    elif action == 'dec':
        next_qty = int(cart.get(pid, 1)) - 1
        if next_qty <= 0:
            cart.pop(pid, None)
        else:
            cart[pid] = next_qty
    elif action == 'remove':
        cart.pop(pid, None)
    elif 'quantity' in request.POST:
        try:
            qty = int(request.POST.get('quantity', 1))
            if qty <= 0:
                cart.pop(pid, None)
            else:
                cart[pid] = qty
        except (TypeError, ValueError):
            pass

    request.session['cart'] = cart
    request.session.modified = True

    if request.headers.get('X-Requested-With') == 'fetch':
        cart_items, cart_total, cart_count = _get_cart_summary(request)
        row = next((item for item in cart_items if item['product'].id == product.id), None)
        return JsonResponse({
            'ok': True,
            'cart_count': cart_count,
            'cart_total': float(cart_total),
            'item_qty': row['quantity'] if row else 0,
            'item_total': float(row['total_price']) if row else 0.0,
        })

    return redirect('cart_view')


@never_cache
def cart_view(request):
    cart_items, cart_total, cart_count = _get_cart_summary(request)
    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'cart_count': cart_count,
        'active_nav': 'cart',
    })


def checkout(request):
    cart_items, cart_total, cart_count = _get_cart_summary(request)
    if not cart_items:
        return redirect('store')

    promo_code = request.POST.get('promo_code', '').strip().upper()
    promo_active = promo_code == 'FORGE10'
    try:
        shipping_cost = Decimal('18.00') if int(request.POST.get('shipping', 0)) == 18 else Decimal('0.00')
    except (TypeError, ValueError):
        shipping_cost = Decimal('0.00')

    # If Stripe isn't installed or using the repository placeholder key, complete as a local demo checkout
    if stripe is None or not settings.STRIPE_SECRET_KEY or settings.STRIPE_SECRET_KEY == 'sk_test_placeholder_key_for_github':
        request.session['last_order_demo'] = True
        return redirect(f"{reverse('success')}?demo=1")

    line_items = []
    for item in cart_items:
        unit_price = item['product'].price
        if promo_active:
            unit_price = (unit_price * Decimal('0.90')).quantize(Decimal('0.01'))
        line_items.append({
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': item['product'].name},
                'unit_amount': int(unit_price * 100),
            },
            'quantity': item['quantity'],
        })

    if shipping_cost > 0:
        line_items.append({
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': 'Next-Day Air Shipping'},
                'unit_amount': int(shipping_cost * 100),
            },
            'quantity': 1,
        })

    success_url = request.build_absolute_uri(reverse('success'))
    cancel_url = request.build_absolute_uri(reverse('cancel'))

    try:
        checkout_session = stripe.checkout.Session.create(
            line_items=line_items,
            mode='payment',
            success_url=success_url,
            cancel_url=cancel_url,
        )
        return redirect(checkout_session.url)
    except stripe.error.AuthenticationError:
        return redirect(f"{reverse('success')}?demo=1")


def success_view(request):
    if 'cart' in request.session:
        del request.session['cart']
    demo_mode = request.GET.get('demo') == '1' or request.session.pop('last_order_demo', False)
    return render(request, 'store/success.html', {
        'demo_mode': demo_mode,
        'cart_count': 0,
        'cart_total': Decimal('0.00'),
    })


def cancel_view(request):
    _, cart_total, cart_count = _get_cart_summary(request)
    return render(request, 'store/cancel.html', {
        'cart_count': cart_count,
        'cart_total': cart_total,
    })
