from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response
from rest_framework import status
from notifications.utils import (create_notification)

# Create your views here.
class CreateConversationView(generics.CreateAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        conversation = serializer.save()
        conversation.participants.add(self.request.user)
    def create(
            self,
            request,
            *args,
            **kwargs
    ):
        participants_ids =request.data.get('participants',[])
        participants_ids.append(request.user.id)
        Conversation = Conversation.objects.all()
        for conversation in conversations:
            ids = list(
                conversation.participants.values_list('id',flat=True)
            )
            if sorted(ids) == sorted(participants_ids):
                serializer = self.get_serializer(conversation)
                return Response (
                    serializer.data,
                    status=status.HTTP_200_OK
                )
        return super().create(
        request,
        *args,
        **kwargs
    )

class MyConversationsView(generics.ListAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        )
    
class SendMessageView(generics.CreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(
            self,
            serializer
                       ):
        conversation = serializer.validated_data['conversation']
        if self.request.user not in conversation.participants.all():
         raise PermissionDenied("you are not a perticipant in this conversation")
        serializer.save(sender=self.request.user)
        message = serializer.save(sender=self.request.user)
        participants = (
        message.conversation.participantas.exclude(id=self.request.user.id)
        )
        for participant in participants:
            create_notification(
                user=participant,
                title="New Message",
                message= f"{self.request.user.username} sent you a message {message.content[:50]}"
            )

class ConversationMessagesView(generics.ListAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        conversation_id = self.kwargs['pk']
        conversation = conversation.objects.get(
            id= conversation_id
        )
        if self.request.user not in conversation.participants.all():
            raise PermissionDenied ("You are not a participant in this conversation")
        return Message.objects.filter(
            conversation_id=conversation_id
        ).order_by('created_at')
    def get_queryset(self):
        conversation = Conversation.objects.get(
            id=self.kwargs['pk']
        )
        if self.request.user not in conversation.participants.all():
         raise PermissionDenied("Access Denied")
        Message.objects.filter(
            conversation=conversation
        ).exclude(
            sender=self.request.user
        ).update(
            is_read=True
        )
        return Message.objects.filter(
            conversation=conversation
        ).order_by(
            'created_at'
        )

    