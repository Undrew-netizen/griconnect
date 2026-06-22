from rest_framework import serializers
from .models import Conversation, Message

class ConversationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversation
        fields = '__all__'

    def create(
            self,
            validated_data
    ):
        participants =validated_data.pop('participants')
        conversation =Conversation.objects.create(**validated_data)
        conversation.participants.set(participants)
        return conversation
        

class MessageSerializer(serializers.ModelSerializer):
    sender_username = serializers.CharField(source='sender.username', read_only=True)
    class Meta:
        
        model = Message
        fields = [
                'id',
                'conversation',
                'sender', 
                'sender_usernane',
                'content',
                'is_read',
                'created_at'
                        ]
        