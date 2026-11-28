
from django.urls import path

from library.models import Video
from library.views import VideoView
from .views import (
    HomeView,
    AudioView, CreateAudioView,
    VideoView, CreateVideoView,
    FileView,  CreateFileView,
    PhotoView, CreatePhotoView
)

urlpatterns = [
    path('', HomeView.as_view(),name='home'),
    path('audio/', AudioView.as_view(), name='audio'),
    path('audio/create', CreateAudioView.as_view(), name='create_audio'),
    path('audio/<int:pk>', AudioView.as_view(), name='audio'),
    path('video/', VideoView.as_view(), name='video'),
    path('video/create', CreateVideoView.as_view(), name='create_video'),
    path('video/<int:pk>', VideoView.as_view(), name='video'),
    path('file/', FileView.as_view(), name='file'),
    path('file/create', CreateFileView.as_view(), name='create_file'),
    path('file/<int:pk>', FileView.as_view(), name='file'),
    path('photo/', PhotoView.as_view(), name='photo'),
    path('photo/create', CreatePhotoView.as_view(), name='create_photo'),
    path('photo/<int:pk>', PhotoView.as_view(), name='photo'),

]