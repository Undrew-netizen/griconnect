from django.urls import path
from .views import (
    CreateConsultationView,
    MyConsultationsView,
    ExpertConsultationsView,
    RespondConsultationView,
    ExpertListView
)
urlpatterns = [
    path('create/', CreateConsultationView.as_view(), name='create-consultation'),  
    path('my-consultations/', MyConsultationsView.as_view(), name='my-consultations'),
    path('expert-consultations/', ExpertConsultationsView.as_view(), name='expert-consultations'),
    path('<int:pk>/respond/', RespondConsultationView.as_view(), name='respond-consultation'),
    path('experts/', ExpertListView.as_view(), name='expert-list'),
]