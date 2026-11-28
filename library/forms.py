
from django import forms
from .models import Audio, Video, File, Photo


class AudioForm(forms.ModelForm):
    class Meta:
        model = Audio
        fields = ('title', 'audio')

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ['title', 'video']

class FileForm(forms.ModelForm):
    class Meta:
        model = File
        fields = ('title', 'file')

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ('title', 'photo')