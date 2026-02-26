from rest_framework import serializers
from enterprises.models import Enterprise
from users.serializers import UserSerializer

class EnterpriseSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    account_manager = UserSerializer(read_only=True)
    
    class Meta:
        model = Enterprise
        fields = [
            'id', 'user', 'company_name', 'email', 'phone', 'employees',
            'monthly_shipments', 'tier', 'discount_percentage', 'account_manager',
            'total_revenue', 'total_shipments', 'status', 'contract_date',
            'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'tier', 'discount_percentage', 'created_at', 'updated_at']