from django.contrib import admin
from .models import TimeCapsule, CapsuleImage, CapsuleVideo, CapsuleMessage

@admin.register(TimeCapsule)
class TimeCapsuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'creator_name', 'created_at', 'open_date', 'status', 'days_until_open']
    list_filter = ['status', 'created_at', 'open_date']
    search_fields = ['title', 'description', 'creator_name']

@admin.register(CapsuleImage)
class CapsuleImageAdmin(admin.ModelAdmin):
    list_display = ['capsule', 'caption', 'uploaded_at']
    list_filter = ['uploaded_at']

@admin.register(CapsuleVideo)
class CapsuleVideoAdmin(admin.ModelAdmin):
    list_display = ['capsule', 'caption', 'uploaded_at']
    list_filter = ['uploaded_at']

@admin.register(CapsuleMessage)
class CapsuleMessageAdmin(admin.ModelAdmin):
    list_display = ['capsule', 'message_type', 'author', 'created_at']
    list_filter = ['message_type', 'created_at']
    search_fields = ['content', 'author']