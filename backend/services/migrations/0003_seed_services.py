from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def seed_services(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')
    Service = apps.get_model('services', 'Service')

    seller_email = 'seed.seller@example.com'
    seller, created = CustomUser.objects.get_or_create(
        email=seller_email,
        defaults={
            'username': 'seed_seller',
            'first_name': 'Seed',
            'last_name': 'Seller',
            'role': 'seller',
            'merchant_id': 'SEEDMERCHANT1',
            'phone_number': '0000000000',
            'location': 'Demo City',
            'gender': 'N/A',
        },
    )

    if created:
        seller.password = make_password('SeedSeller123!')
        seller.save(update_fields=['password'])

    if seller.role != 'seller':
        seller.role = 'seller'
        seller.save(update_fields=['role'])

    seed_data = [
        {
            'service_name': 'Interior Wall Painting',
            'description': 'Professional interior wall painting with smooth finish and clean edges.',
            'price': '250.00',
            'duration_of_service': '1-2 days',
            'rating': '4.60',
        },
        {
            'service_name': 'Exterior Surface Repaint',
            'description': 'Exterior repaint service with weather-resistant coating and prep work included.',
            'price': '480.00',
            'duration_of_service': '2-4 days',
            'rating': '4.75',
        },
        {
            'service_name': 'Wood Staining & Sealing',
            'description': 'Surface staining and sealing for long-lasting protection and premium appearance.',
            'price': '320.00',
            'duration_of_service': '1-3 days',
            'rating': '4.50',
        },
    ]

    for item in seed_data:
        Service.objects.update_or_create(
            seller=seller,
            service_name=item['service_name'],
            defaults={
                'description': item['description'],
                'price': item['price'],
                'duration_of_service': item['duration_of_service'],
                'rating': item['rating'],
            },
        )


def unseed_services(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')
    Service = apps.get_model('services', 'Service')

    seller_email = 'seed.seller@example.com'
    Service.objects.filter(seller__email=seller_email, service_name__in=[
        'Interior Wall Painting',
        'Exterior Surface Repaint',
        'Wood Staining & Sealing',
    ]).delete()

    # Remove seed user only if they no longer own any services.
    try:
        seller = CustomUser.objects.get(email=seller_email)
    except CustomUser.DoesNotExist:
        return

    if not Service.objects.filter(seller=seller).exists():
        seller.delete()


class Migration(migrations.Migration):

    dependencies = [
        ('services', '0002_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(seed_services, unseed_services),
    ]
