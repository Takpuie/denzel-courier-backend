from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from chat.models import Conversation, Message
from chat.serializers import ConversationSerializer, MessageSerializer


class ConversationViewSet(viewsets.ModelViewSet):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Conversation.objects.all()
        return Conversation.objects.filter(user=user)
    
    @action(detail=True, methods=['post'])
    def send_message(self, request, pk=None):
        """Send message in conversation"""
        conversation = self.get_object()
        text = request.data.get('text')
        
        if not text:
            return Response({'error': 'Message text required'}, status=status.HTTP_400_BAD_REQUEST)
        
        message = Message.objects.create(
            conversation=conversation,
            sender='admin' if request.user.role == 'admin' else 'user',
            sender_user=request.user,
            text=text
        )
        
        conversation.last_message = text
        conversation.save()
        
        return Response(MessageSerializer(message).data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        """Mark all messages as read"""
        conversation = self.get_object()
        Message.objects.filter(conversation=conversation, is_read=False).update(is_read=True)
        conversation.unread_count = 0
        conversation.save()
        return Response({'message': 'Marked as read'})