from django.urls import path
from . import views

urlpatterns = [
    path('capsules/create/', views.TimeCapsuleCreateWithContent.as_view(), name='create-with-content'),
    path('capsules/images/', views.CapsuleImageView.as_view(), name='add-image'),
    path('capsules/videos/', views.CapsuleVideoView.as_view(), name='add-video'),
    path('capsules/messages/', views.CapsuleMessageView.as_view(), name='add-message'),
    path('capsules/', views.TimeCapsuleListView.as_view(), name='capsule-list'),
    path('capsules/<uuid:id>/', views.TimeCapsuleDetailView.as_view(), name='capsule-detail'),
    path('capsules/<uuid:id>/open/', views.OpenCapsuleView.as_view(), name='capsule-open'),
    path('capsules/scheduled/', views.ScheduledCapsulesView.as_view(), name='scheduled-capsules'),
    path('', views.api_overview, name='api-overview'),
]