from django.urls import path
from .views import (
    
    CreateConversationView,
    MyConversationsView,
    SendMessageView,
    ConversationMessagesView
)

urlpatterns = [
    path('conversations/create', MyConversationsView.as_view()),
    path('conversations/', MyConversationsView.as_view()),
    path('messege/send', SendMessageView.as_view()),
    path('conversations/<int:pk>/messages/', ConversationMessagesView.as_view())
]