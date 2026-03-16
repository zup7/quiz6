from rest_framework import serializers

from .models import SellerApplication


class SellerApplicationSerializer(serializers.ModelSerializer):
    applicant_name = serializers.SerializerMethodField()
    applicant_email = serializers.SerializerMethodField()

    class Meta:
        model = SellerApplication
        fields = [
            'id',
            'user',
            'applicant_name',
            'applicant_email',
            'status',
            'decline_reason',
            'created_at',
        ]
        read_only_fields = ['id', 'user', 'status', 'decline_reason', 'created_at']

    def get_applicant_name(self, obj):
        return f'{obj.user.first_name} {obj.user.last_name}'.strip() or obj.user.username

    def get_applicant_email(self, obj):
        return obj.user.email
