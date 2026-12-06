from decimal import Decimal
from django.test import TestCase
from django.urls import reverse
from .models import Product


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

        res_cat = self.client.get(reverse('catalog'))
        self.assertEqual(res_cat.status_code, 200)
        self.assertContains(res_cat, 'MF-75 CNC Aluminum')

    def test_product_detail_and_compatibility_redirect(self):
        res_detail = self.client.get(reverse('product_detail', args=[self.mobo.id]))
        self.assertEqual(res_detail.status_code, 200)
        self.assertContains(res_detail, 'MF-X870E-PRO-01')

        res_compat = self.client.get(reverse('compatibility'))
        self.assertRedirects(res_compat, reverse('product_detail', args=[self.mobo.id]))

    def test_session_cart_add_update_and_checkout(self):
        # Fetch add-to-cart
        res_add = self.client.post(
            reverse('add_to_cart', args=[self.mobo.id]),
            {'quantity': 2},
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_add.status_code, 200)
        data = res_add.json()
        self.assertTrue(data['ok'])
        self.assertEqual(data['cart_count'], 2)
        self.assertEqual(data['cart_total'], 778.0)

        # Update cart decrement
        res_dec = self.client.post(
            reverse('update_cart', args=[self.mobo.id]),
            {'action': 'dec'},
            HTTP_X_REQUESTED_WITH='fetch',
        )
        self.assertEqual(res_dec.status_code, 200)
        self.assertEqual(res_dec.json()['item_qty'], 1)

        # Cart page renders item
        res_cart = self.client.get(reverse('cart_view'))
        self.assertEqual(res_cart.status_code, 200)
        self.assertContains(res_cart, 'X870E Carbon Pro ATX')

        # Demo checkout redirects to success and clears cart
        res_checkout = self.client.post(reverse('checkout'), {'shipping': '18', 'promo_code': 'FORGE10'})
        self.assertEqual(res_checkout.status_code, 302)
        self.assertIn(reverse('success'), res_checkout.url)

        res_success = self.client.get(res_checkout.url)
        self.assertEqual(res_success.status_code, 200)
        self.assertEqual(self.client.session.get('cart'), None)
