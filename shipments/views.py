from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from shipments.models import Shipment, ShipmentUpdate
from shipments.serializers import ShipmentSerializer, ShipmentUpdateSerializer


class ShipmentViewSet(viewsets.ModelViewSet):
    serializer_class = ShipmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'customer']
    search_fields = ['tracking_id', 'recipient_name']
    ordering_fields = ['created_at', 'status']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Filter based on user role"""
        user = self.request.user
        if user.role == 'admin':
            return Shipment.objects.all()
        elif user.role == 'driver':
            return Shipment.objects.filter(driver=user)
        else:  # customer
            return Shipment.objects.filter(customer=user)
    
    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
    
    @action(detail=False, methods=['get'])
    def track(self, request):
        """Track shipment by tracking ID"""
        tracking_id = request.query_params.get('id')
        if not tracking_id:
            return Response({'error': 'Tracking ID required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            shipment = Shipment.objects.get(tracking_id=tracking_id)
            serializer = self.get_serializer(shipment)
            return Response(serializer.data)
        except Shipment.DoesNotExist:
            return Response({'error': 'Shipment not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'])
    def assign_driver(self, request, pk=None):
        """Assign driver to shipment (admin only)"""
        if request.user.role != 'admin':
            return Response({'error': 'Only admins can assign drivers'}, status=status.HTTP_403_FORBIDDEN)
        
        shipment = self.get_object()
        driver_id = request.data.get('driver_id')
        
        try:
            driver = CustomUser.objects.get(id=driver_id, role='driver')
            shipment.driver = driver
            shipment.status = 'in_transit'
            shipment.save()
            return Response(ShipmentSerializer(shipment).data)
        except CustomUser.DoesNotExist:
            return Response({'error': 'Driver not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['post'])
    def bulk_create(self, request):
        """Create multiple shipments at once"""
        shipments_data = request.data.get('shipments', [])
        if not shipments_data:
            return Response({'error': 'Shipments data required'}, status=status.HTTP_400_BAD_REQUEST)
        
        created_shipments = []
        for shipment_data in shipments_data:
            shipment_data['customer'] = request.user.id
            serializer = self.get_serializer(data=shipment_data)
            if serializer.is_valid():
                shipment = serializer.save(customer=request.user)
                created_shipments.append(shipment)
        
        return Response({
            'count': len(created_shipments),
            'shipments': ShipmentSerializer(created_shipments, many=True).data
        }, status=status.HTTP_201_CREATED)