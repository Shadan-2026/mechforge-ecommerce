from decimal import Decimal
import uuid
try:
    import stripe
except ImportError:
    stripe = None
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .models import Order, Product

if stripe is not None:
    stripe.api_key = settings.STRIPE_SECRET_KEY


def _is_stripe_configured():
    return bool(
        stripe is not None
        and settings.STRIPE_SECRET_KEY
        and settings.STRIPE_SECRET_KEY != 'sk_test_placeholder_key_for_github'
    )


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


def _compute_order_amounts(cart_total, shipping_raw, promo_raw):
    promo_code = (promo_raw or '').strip().upper()
    promo_active = promo_code == 'FORGE10'
    discount = (cart_total * Decimal('0.10')).quantize(Decimal('0.01')) if promo_active else Decimal('0.00')
    try:
        shipping_cost = Decimal('18.00') if int(shipping_raw or 0) == 18 else Decimal('0.00')
    except (TypeError, ValueError):
        shipping_cost = Decimal('0.00')
    total = (cart_total - discount + shipping_cost).quantize(Decimal('0.01'))
    return promo_code if promo_active else '', discount, shipping_cost, total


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
        'stripe_configured': _is_stripe_configured(),
    })


@require_POST
def process_gateway_payment(request):
    cart_items, cart_total, _ = _get_cart_summary(request)
    if not cart_items:
        if request.headers.get('X-Requested-With') == 'fetch':
            return JsonResponse({'ok': False, 'error': 'Your Build Cart is empty.'}, status=400)
        return redirect('store')

    payment_method = request.POST.get('payment_method', 'card').strip().lower()
    customer_name = request.POST.get('customer_name', '').strip() or 'Alex Mercer'
    customer_email = request.POST.get('customer_email', '').strip() or 'alex.mercer@studio.io'
    promo_code, discount, shipping_cost, total = _compute_order_amounts(
        cart_total,
        request.POST.get('shipping', 0),
        request.POST.get('promo_code', ''),
    )

    card_last4 = ''
    if payment_method == 'upi':
        upi_id = request.POST.get('upi_id', '').strip().lower()
        if not upi_id or '@' not in upi_id:
            return JsonResponse({'ok': False, 'error': 'Enter a valid test UPI ID (e.g. alex@okaxis).'}, status=400)
        if upi_id.startswith('fail@'):
            return JsonResponse(
                {'ok': False, 'error': 'UPI collect request declined by test sandbox bank. Try alex@okaxis.'},
                status=402,
            )
        method_label = 'test_upi'
    else:
        digits = ''.join(ch for ch in request.POST.get('card_number', '') if ch.isdigit())
        expiry = request.POST.get('card_expiry', '').strip()
        cvc = ''.join(ch for ch in request.POST.get('card_cvc', '') if ch.isdigit())
        if len(digits) < 13 or len(digits) > 19:
            return JsonResponse({'ok': False, 'error': 'Enter a valid 16-digit test card number.'}, status=400)
        if '/' not in expiry or len(expiry) < 4:
            return JsonResponse({'ok': False, 'error': 'Enter a valid expiry date (MM/YY).'}, status=400)
        if len(cvc) < 3:
            return JsonResponse({'ok': False, 'error': 'Enter a valid 3 or 4 digit CVC.'}, status=400)
        if digits.endswith('0002'):
            return JsonResponse(
                {'ok': False, 'error': 'Test card declined by issuer (4000 •••• 0002). Use 4242 •••• 4242 to approve.'},
                status=402,
            )
        card_last4 = digits[-4:]
        method_label = 'test_card'

    order_number = f"MF-{uuid.uuid4().hex[:6].upper()}"
    transaction_id = f"TXN-{uuid.uuid4().hex[:10].upper()}"

    order = Order.objects.create(
        order_number=order_number,
        transaction_id=transaction_id,
        customer_name=customer_name,
        customer_email=customer_email,
        payment_method=method_label,
        card_last4=card_last4,
        promo_code=promo_code,
        subtotal=cart_total,
        discount=discount,
        shipping_cost=shipping_cost,
        total=total,
        status='PAID',
        items_json=[
            {
                'name': item['product'].name,
                'sku': item['product'].sku,
                'quantity': item['quantity'],
                'unit_price': str(item['product'].price),
                'line_total': str(item['total_price']),
            }
            for item in cart_items
        ],
    )

    request.session['last_order_id'] = order.id
    request.session.pop('cart', None)
    request.session.modified = True

    success_redirect = f"{reverse('success')}?order={order.order_number}"
    if request.headers.get('X-Requested-With') == 'fetch':
        return JsonResponse({
            'ok': True,
            'order_number': order.order_number,
            'transaction_id': order.transaction_id,
            'redirect_url': success_redirect,
        })
    return redirect(success_redirect)


def checkout(request):
    cart_items, cart_total, _ = _get_cart_summary(request)
    if not cart_items:
        return redirect('store')

    promo_code, discount, shipping_cost, total = _compute_order_amounts(
        cart_total,
        request.POST.get('shipping', 0),
        request.POST.get('promo_code', ''),
    )

    # If Stripe isn't installed or using the repository placeholder key, record a free sandbox order
    if not _is_stripe_configured():
        order = Order.objects.create(
            order_number=f"MF-{uuid.uuid4().hex[:6].upper()}",
            transaction_id=f"TXN-{uuid.uuid4().hex[:10].upper()}",
            customer_name=request.POST.get('customer_name', '').strip() or 'Alex Mercer',
            customer_email=request.POST.get('customer_email', '').strip() or 'alex.mercer@studio.io',
            payment_method='test_sandbox',
            promo_code=promo_code,
            subtotal=cart_total,
            discount=discount,
            shipping_cost=shipping_cost,
            total=total,
            status='PAID',
            items_json=[
                {
                    'name': item['product'].name,
                    'sku': item['product'].sku,
                    'quantity': item['quantity'],
                    'unit_price': str(item['product'].price),
                    'line_total': str(item['total_price']),
                }
                for item in cart_items
            ],
        )
        request.session['last_order_id'] = order.id
        request.session['last_order_demo'] = True
        return redirect(f"{reverse('success')}?order={order.order_number}&demo=1")

    line_items = []
    for item in cart_items:
        unit_price = item['product'].price
        if promo_code == 'FORGE10':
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
    order_number = request.GET.get('order', '').strip()
    order = None
    if order_number:
        order = Order.objects.filter(order_number=order_number).first()
    elif request.session.get('last_order_id'):
        order = Order.objects.filter(id=request.session.pop('last_order_id')).first()

    demo_mode = request.GET.get('demo') == '1' or request.session.pop('last_order_demo', False)
    return render(request, 'store/success.html', {
        'demo_mode': demo_mode,
        'order': order,
        'cart_count': 0,
        'cart_total': Decimal('0.00'),
    })


def cancel_view(request):
    _, cart_total, cart_count = _get_cart_summary(request)
    return render(request, 'store/cancel.html', {
        'cart_count': cart_count,
        'cart_total': cart_total,
    })
