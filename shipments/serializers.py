from rest_framework import serializers
from shipments.models import Shipment, ShipmentUpdate
from users.serializers import UserSerializer

class ShipmentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShipmentUpdate
        fields = ['id', 'status', 'location', 'notes', 'updated_by', 'created_at']
        read_only_fields = ['id', 'created_at']


class ShipmentSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    driver = UserSerializer(read_only=True)
    updates = ShipmentUpdateSerializer(many=True, read_only=True)
    
    class Meta:
        model = Shipment
        fields = [
            'id', 'tracking_id', 'customer', 'driver', 'from_address', 'to_address',
            'weight', 'description', 'recipient_name', 'recipient_phone', 'status',
            'current_location', 'price', 'estimated_delivery', 'actual_delivery',
            'updates', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'tracking_id', 'created_at', 'updated_at']