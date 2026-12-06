from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0002_product_image'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='badge',
            field=models.CharField(blank=True, default='', max_length=120),
        ),
        migrations.AddField(
            model_name='product',
            name='catalog_badge',
            field=models.CharField(blank=True, default='', max_length=120),
        ),
        migrations.AddField(
            model_name='product',
            name='category',
            field=models.CharField(
                blank=True,
                choices=[
                    ('motherboard', 'Motherboards'),
                    ('keyboard', 'Keyboards'),
                    ('mouse', 'Mice'),
                    ('ram', 'DDR5 RAM'),
                    ('wifi', 'Wi-Fi Modules'),
                    ('hardware', 'Hardware'),
                ],
                default='hardware',
                max_length=50,
            ),
        ),
        migrations.AddField(
            model_name='product',
            name='in_stock',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='product',
            name='sku',
            field=models.CharField(blank=True, default='', max_length=64),
        ),
        migrations.AddField(
            model_name='product',
            name='spec_summary',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        migrations.AddField(
            model_name='product',
            name='specs_json',
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name='product',
            name='static_image',
            field=models.CharField(blank=True, default='', max_length=200),
        ),
    ]
