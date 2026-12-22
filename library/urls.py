from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from .views import (
    HomeView,
    AudioView, CreateAudioView, DetailAudioView,DeleteAudioView,
    VideoView, CreateVideoView, DetailVideoView,DeleteVideoView,
    FileView,  CreateFileView, DetailFileView,DeleteFileView,
    PhotoView, CreatePhotoView, DetailPhotoView,DeletePhotoView
)

urlpatterns = [
    path('login/',LoginView.as_view(template_name='login.html',redirect_authenticated_user= True,),name='login'),

    path('logout/',LogoutView.as_view(), name='logout'),
    path('', HomeView.as_view(),name='home'),

    path('audio/', AudioView.as_view(), name='audio'),
    path('audio/<int:pk>/',DetailAudioView.as_view(),name='detail_audio'),
    path('audio/create', CreateAudioView.as_view(), name='create_audio'),
    path('audio/<int:pk>/delete/', DeleteAudioView.as_view(), name='delete_audio'),

    path('video/', VideoView.as_view(), name='video'),
    path('video/<int:pk>/',DetailVideoView.as_view(), name='detail_video'),
    path('video/create', CreateVideoView.as_view(), name='create_video'),
    path('video/<int:pk>/delete/', DeleteVideoView.as_view(), name='delete_video'),

    path('file/', FileView.as_view(), name='file'),
    path('file/<int:pk>/',DetailFileView.as_view(),name='detail_file'),
    path('file/create/', CreateFileView.as_view(), name='create_file'),
    path('file/<int:pk>/delete/', DeleteFileView.as_view(), name='delete_file'),


    path('photo/', PhotoView.as_view(), name='photo'),
    path('photo/<int:pk>/',DetailPhotoView.as_view(),name='detail_photo'),
    path('photo/create', CreatePhotoView.as_view(), name='create_photo'),
    path('photo/<int:pk>/delete/', DeletePhotoView.as_view(), name='delete_photo'),

]