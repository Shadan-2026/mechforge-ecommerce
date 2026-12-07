from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0003_product_stitch_fields'),
    ]

    operations = [
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('order_number', models.CharField(max_length=32, unique=True)),
                ('transaction_id', models.CharField(max_length=64)),
                ('customer_name', models.CharField(blank=True, default='', max_length=120)),
                ('customer_email', models.EmailField(blank=True, default='', max_length=254)),
                ('payment_method', models.CharField(default='test_card', max_length=40)),
                ('card_last4', models.CharField(blank=True, default='', max_length=4)),
                ('promo_code', models.CharField(blank=True, default='', max_length=32)),
                ('subtotal', models.DecimalField(decimal_places=2, max_digits=10)),
                ('discount', models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                ('shipping_cost', models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                ('total', models.DecimalField(decimal_places=2, max_digits=10)),
                (
                    'status',
                    models.CharField(
                        choices=[('PAID', 'Paid'), ('FAILED', 'Failed'), ('PENDING', 'Pending')],
                        default='PAID',
                        max_length=20,
                    ),
                ),
                ('items_json', models.JSONField(blank=True, default=list)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
