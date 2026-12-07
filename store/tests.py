from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Order, Product


class MechForgeStoreTests(TestCase):
    def setUp(self):
        self.mobo = Product.objects.create(
            name='X870E Carbon Pro ATX',
            sku='MF-X870E-PRO-01',
            category='motherboard',
            badge='MOTHERBOARD · AM5',
            catalog_badge='AM5 · ATX · WI-FI 7',
            spec_summary='AM5 / DDR5-8000 / 5GbE',
            price=Decimal('389.00'),
            description='20+2+2 phase 110A VRM, dual PCIe 5.0 M.2 slots, and integrated Wi-Fi 7.',
            static_image='store/images/prod_motherboard.jpg',
        )
        self.keyboard = Product.objects.create(
            name='MF-75 CNC Aluminum',
            sku='MF-KB-75HE-01',
            category='keyboard',
            badge='KEYBOARD · HALL EFFECT',
            catalog_badge='75% · HALL EFFECT · 8KHZ',
            spec_summary='75% / Hall Effect / 8KHz',
            price=Decimal('189.00'),
            description='Gasket-mounted 75% chassis with adjustable 0.1mm actuation magnetic switches.',
            static_image='store/images/prod_keyboard.jpg',
        )

    def test_storefront_and_catalog_views(self):
        res_home = self.client.get(reverse('store'))
        self.assertEqual(res_home.status_code, 200)
        self.assertContains(res_home, 'X870E Carbon Pro ATX')
        self.assertContains(res_home, 'toggleTheme()')

        res_cat = self.client.get(reverse('catalog'))
        self.assertEqual(res_cat.status_code, 200)
        self.assertContains(res_cat, 'MF-75 CNC Aluminum')

    def test_product_detail_and_compatibility_redirect(self):
        res_detail = self.client.get(reverse('product_detail', args=[self.mobo.id]))
        self.assertEqual(res_detail.status_code, 200)
        self.assertContains(res_detail, 'MF-X870E-PRO-01')

        res_compat = self.client.get(reverse('compatibility'))
        self.assertRedirects(res_compat, reverse('product_detail', args=[self.mobo.id]))

    def test_gateway_declines_and_approves_order(self):
        self.client.post(
            reverse('add_to_cart', args=[self.mobo.id]),
            {'quantity': 1},
            HTTP_X_REQUESTED_WITH='fetch',
        )

        # Declined test card returns 402 and preserves cart
        res_decline = self.client.post(
            reverse('gateway_checkout'),
            {
                'payment_method': 'card',
                'card_number': '4000 0000 0000 0002',
                'card_expiry': '12/28',
                'card_cvc': '999',
                'shipping': '0',
                'promo_code': '',
            },
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_decline.status_code, 402)
        self.assertFalse(res_decline.json()['ok'])
        self.assertEqual(Order.objects.count(), 0)

        # Approved test card with FORGE10 + Next-Day Air creates Order and clears cart
        res_approve = self.client.post(
            reverse('gateway_checkout'),
            {
                'payment_method': 'card',
                'card_number': '4242 4242 4242 4242',
                'card_expiry': '12/28',
                'card_cvc': '424',
                'customer_name': 'Alex Mercer',
                'customer_email': 'alex@studio.io',
                'shipping': '18',
                'promo_code': 'FORGE10',
            },
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_approve.status_code, 200)
        payload = res_approve.json()
        self.assertTrue(payload['ok'])
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.first()
        self.assertEqual(order.total, Decimal('368.10'))
        self.assertEqual(order.card_last4, '4242')

        res_success = self.client.get(payload['redirect_url'])
        self.assertEqual(res_success.status_code, 200)
        self.assertContains(res_success, order.order_number)
        self.assertEqual(self.client.session.get('cart'), None)

    def test_upi_gateway_and_fallback_checkout(self):
        self.client.post(
            reverse('add_to_cart', args=[self.keyboard.id]),
            {'quantity': 1},
            HTTP_X_REQUESTED_WITH='fetch',
        )
        res_upi_fail = self.client.post(
            reverse('gateway_checkout'),
            {'payment_method': 'upi', 'upi_id': 'fail@upi'},
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_upi_fail.status_code, 402)

        res_upi_ok = self.client.post(
            reverse('gateway_checkout'),
            {'payment_method': 'upi', 'upi_id': 'alex@okaxis'},
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_upi_ok.status_code, 200)
        self.assertEqual(Order.objects.first().payment_method, 'test_upi')
