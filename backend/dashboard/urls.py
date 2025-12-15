from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('media-library/', views.media_library, name='media_library'),
    path('configure/', views.configure, name='configure'),
    path('video_feed', views.video_feed, name='video_feed'),
]
