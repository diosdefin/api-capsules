from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from .models import TimeCapsule, CapsuleImage, CapsuleVideo, CapsuleMessage
from .serializers import (
    TimeCapsuleListSerializer, TimeCapsuleDetailSerializer, 
    TimeCapsuleCreateSerializer,
    CapsuleImageSerializer,  # ДОБАВЬ ЭТОТ ИМПОРТ
    CapsuleVideoSerializer,   # ДОБАВЬ ЭТОТ ИМПОРТ
    CapsuleMessageSerializer  # ДОБАВЬ ЭТОТ ИМПОРТ
)

# ПРОСТОЙ КЛАСС ДЛЯ СОЗДАНИЯ КАПСУЛЫ
class TimeCapsuleCreateWithContent(generics.ListCreateAPIView):
    queryset = TimeCapsule.objects.all()
    serializer_class = TimeCapsuleCreateSerializer

class TimeCapsuleListView(generics.ListAPIView):
    queryset = TimeCapsule.objects.all().order_by('-created_at')
    serializer_class = TimeCapsuleListSerializer

class TimeCapsuleDetailView(generics.RetrieveAPIView):
    queryset = TimeCapsule.objects.all()
    serializer_class = TimeCapsuleDetailSerializer
    lookup_field = 'id'

# ОТДЕЛЬНЫЕ КЛАССЫ ДЛЯ ДОБАВЛЕНИЯ КОНТЕНТА
class CapsuleImageView(generics.ListCreateAPIView):
    queryset = CapsuleImage.objects.all()
    serializer_class = CapsuleImageSerializer

class CapsuleVideoView(generics.ListCreateAPIView):
    queryset = CapsuleVideo.objects.all()
    serializer_class = CapsuleVideoSerializer

class CapsuleMessageView(generics.ListCreateAPIView):
    queryset = CapsuleMessage.objects.all()
    serializer_class = CapsuleMessageSerializer

class OpenCapsuleView(generics.RetrieveAPIView):
    queryset = TimeCapsule.objects.all()
    serializer_class = TimeCapsuleDetailSerializer
    lookup_field = 'id'
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        
        if not instance.is_ready_to_open:
            return Response(
                {"error": f"This capsule is not ready to open yet. {instance.days_until_open} days remaining."},
                status=status.HTTP_423_LOCKED
            )
        
        if instance.status == 'active':
            instance.status = 'opened'
            instance.save()
        
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

class ScheduledCapsulesView(generics.ListAPIView):
    serializer_class = TimeCapsuleListSerializer
    
    def get_queryset(self):
        return TimeCapsule.objects.filter(
            open_date__lte=timezone.now(),
            status='active'
        ).order_by('open_date')

@api_view(['GET'])
def api_overview(request):
    endpoints = {
        'message': 'Digital Memory Capsule API',
        'endpoints': {
            'Create Capsule': 'GET/POST /api/capsules/create-with-content/',
            'Add Photo to Capsule': 'POST /api/capsules/images/',
            'Add Video to Capsule': 'POST /api/capsules/videos/',
            'Add Message to Capsule': 'POST /api/capsules/messages/',
            'List Capsules': 'GET /api/capsules/',
            'Capsule Details': 'GET /api/capsules/<uuid:id>/',
            'Open Capsule': 'GET /api/capsules/<uuid:id>/open/',
            'Ready to Open Capsules': 'GET /api/capsules/scheduled/',
        },
        'instructions': '1. Create capsule 2. Add content using capsule ID'
    }
    return Response(endpoints)