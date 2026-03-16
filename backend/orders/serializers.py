from rest_framework import serializers

from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    service_name = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id',
            'buyer',
            'service',
            'service_name',
            'paypal_transaction_id',
            'price_paid',
            'date_purchased',
        ]
        read_only_fields = ['id', 'buyer', 'date_purchased']

    def get_service_name(self, obj):
        return obj.service.service_name
