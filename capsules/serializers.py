from rest_framework import serializers
from .models import TimeCapsule, CapsuleImage, CapsuleVideo, CapsuleMessage
from datetime import datetime, timedelta

class CapsuleImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    capsule = serializers.PrimaryKeyRelatedField(queryset=TimeCapsule.objects.all())  # ДОБАВЬ ЭТО
    
    class Meta:
        model = CapsuleImage
        fields = ['id', 'capsule', 'image', 'image_url', 'caption', 'uploaded_at']  # ДОБАВЬ capsule
        read_only_fields = ['id', 'uploaded_at']
    
    def get_image_url(self, obj):
        if obj.image:
            return obj.image.url
        return None

class CapsuleVideoSerializer(serializers.ModelSerializer):
    video_url = serializers.SerializerMethodField()
    capsule = serializers.PrimaryKeyRelatedField(queryset=TimeCapsule.objects.all())  # ДОБАВЬ ЭТО
    
    class Meta:
        model = CapsuleVideo
        fields = ['id', 'capsule', 'video', 'video_url', 'caption', 'uploaded_at']  # ДОБАВЬ capsule
        read_only_fields = ['id', 'uploaded_at']
    
    def get_video_url(self, obj):
        if obj.video:
            return obj.video.url
        return None

class CapsuleMessageSerializer(serializers.ModelSerializer):
    capsule = serializers.PrimaryKeyRelatedField(queryset=TimeCapsule.objects.all())  # ДОБАВЬ ЭТО
    
    class Meta:
        model = CapsuleMessage
        fields = ['id', 'capsule', 'message_type', 'content', 'author', 'created_at']  # ДОБАВЬ capsule
        read_only_fields = ['id', 'created_at']

# Остальные сериализаторы без изменений...
class TimeCapsuleListSerializer(serializers.ModelSerializer):
    images_count = serializers.SerializerMethodField()
    videos_count = serializers.SerializerMethodField()
    messages_count = serializers.SerializerMethodField()
    days_until_open = serializers.SerializerMethodField()
    
    class Meta:
        model = TimeCapsule
        fields = [
            'id', 'title', 'creator_name', 'created_at', 
            'open_date', 'status', 'days_until_open',
            'images_count', 'videos_count', 'messages_count'
        ]
    
    def get_images_count(self, obj):
        return obj.images.count()
    
    def get_videos_count(self, obj):
        return obj.videos.count()
    
    def get_messages_count(self, obj):
        return obj.messages.count()
    
    def get_days_until_open(self, obj):
        return obj.days_until_open

class TimeCapsuleDetailSerializer(TimeCapsuleListSerializer):
    images = CapsuleImageSerializer(many=True, read_only=True)
    videos = CapsuleVideoSerializer(many=True, read_only=True)
    messages = CapsuleMessageSerializer(many=True, read_only=True)
    
    class Meta(TimeCapsuleListSerializer.Meta):
        fields = TimeCapsuleListSerializer.Meta.fields + [
            'description', 'images', 'videos', 'messages'
        ]

class TimeCapsuleCreateSerializer(serializers.ModelSerializer):
    open_date = serializers.DateTimeField(required=True)
    
    class Meta:
        model = TimeCapsule
        fields = ['title', 'description', 'creator_name', 'open_date']
    
    def validate_open_date(self, value):
        if value <= datetime.now().replace(tzinfo=value.tzinfo):
            raise serializers.ValidationError("Open date must be in the future")
        return value