from django.db import models
import os
import uuid
from datetime import datetime, timedelta

def capsule_media_path(instance, filename):
    return f'capsules/{instance.capsule.id}/{filename}'

class TimeCapsule(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('opened', 'Opened'),
        ('expired', 'Expired'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    creator_name = models.CharField(max_length=100, default='Anonymous')
    created_at = models.DateTimeField(auto_now_add=True)
    open_date = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    
    @property
    def days_until_open(self):
        now = datetime.now().replace(tzinfo=self.open_date.tzinfo)
        delta = self.open_date - now
        return max(0, delta.days)
    
    @property
    def is_ready_to_open(self):
        now = datetime.now().replace(tzinfo=self.open_date.tzinfo)
        return now >= self.open_date and self.status == 'active'
    
    def __str__(self):
        return f"{self.title} (Opens: {self.open_date.date()})"

class CapsuleImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    capsule = models.ForeignKey(TimeCapsule, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to=capsule_media_path)
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Image for {self.capsule.title}"

class CapsuleVideo(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    capsule = models.ForeignKey(TimeCapsule, related_name='videos', on_delete=models.CASCADE)
    video = models.FileField(upload_to=capsule_media_path)
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Video for {self.capsule.title}"

class CapsuleMessage(models.Model):
    MESSAGE_TYPES = [
        ('memory', 'Memory'),
        ('wish', 'Wish'),
        ('prediction', 'Prediction'),
        ('secret', 'Secret'),
        ('advice', 'Advice'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    capsule = models.ForeignKey(TimeCapsule, related_name='messages', on_delete=models.CASCADE)
    message_type = models.CharField(max_length=20, choices=MESSAGE_TYPES, default='memory')
    content = models.TextField()
    author = models.CharField(max_length=100, default='Anonymous')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.message_type} by {self.author}"