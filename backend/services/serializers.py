from rest_framework import serializers

from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    seller_name = serializers.SerializerMethodField()
    seller_merchant_id = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = [
            'id',
            'seller',
            'seller_name',
            'seller_merchant_id',
            'service_name',
            'description',
            'price',
            'duration_of_service',
            'sample_image',
            'rating',
            'created_at',
        ]
        read_only_fields = ['id', 'seller', 'created_at']

    def get_seller_name(self, obj):
        full_name = f'{obj.seller.first_name} {obj.seller.last_name}'.strip()
        return full_name or obj.seller.username

    def get_seller_merchant_id(self, obj):
        return obj.seller.merchant_id

    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request')
        sample_image = data.get('sample_image')
        if request and sample_image and not sample_image.startswith('http'):
            data['sample_image'] = request.build_absolute_uri(sample_image)
        return data
