from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from enterprises.models import Enterprise
from enterprises.serializers import EnterpriseSerializer


class EnterpriseViewSet(viewsets.ModelViewSet):
    serializer_class = EnterpriseSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Enterprise.objects.all()
        return Enterprise.objects.filter(user=user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def inquiry(self, request):
        """Submit enterprise inquiry without login"""
        serializer = EnterpriseSerializer(data=request.data)
        if serializer.is_valid():
            enterprise = serializer.save(status='pending')
            return Response(EnterpriseSerializer(enterprise).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get enterprise statistics"""
        if request.user.role != 'admin':
            return Response({'error': 'Admin only'}, status=status.HTTP_403_FORBIDDEN)
        
        enterprises = Enterprise.objects.filter(status='active')
        stats = {
            'total_enterprises': enterprises.count(),
            'total_revenue': sum(e.total_revenue for e in enterprises),
            'total_shipments': sum(e.total_shipments for e in enterprises),
            'average_discount': sum(e.discount_percentage for e in enterprises) / len(enterprises) if enterprises.exists() else 0
        }
        return Response(stats)