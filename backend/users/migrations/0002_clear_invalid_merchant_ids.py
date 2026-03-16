from django.db import migrations


def clear_invalid_merchant_ids(apps, schema_editor):
    CustomUser = apps.get_model('users', 'CustomUser')

    # Keep only merchant IDs that match PayPal merchant id pattern.
    for user in CustomUser.objects.exclude(merchant_id='').iterator():
        merchant_id = (user.merchant_id or '').strip().upper()
        if len(merchant_id) != 13 or any(ch in '01IO' for ch in merchant_id):
            user.merchant_id = ''
            user.save(update_fields=['merchant_id'])


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(clear_invalid_merchant_ids, migrations.RunPython.noop),
    ]
