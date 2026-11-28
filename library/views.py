from django.shortcuts import render, redirect
from django.views import View
from .models import Audio ,Video ,File ,Photo
from .forms import AudioForm ,VideoForm ,FileForm ,PhotoForm


class HomeView(View):
    def get(self, request):
        return render(
            request,
            "home.html"
        )



class AudioView(View):
    def get(self, request):
        audios = Audio.objects.all()
        return render(
            request,
            'audio/audio.html',
            {
                'audios': audios
            }
        )
class CreateAudioView(View):
    def get(self, request):
        form = AudioForm()
        return render(
            request,
            'audio/create_audio.html',
            {
                'form': form
            }
        )
    def post(self, request):
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audio')

class VideoView(View):
    def get(self, request):
        videos = Video.objects.all()
        return render(
            request,
            'video/videos.html',
            {
                'videos': videos
            }
        )
class CreateVideoView(View):
    def get(self, request):
        form = VideoForm()
        return render(
            request,
            'video/create_video.html',
            {
                'form': form
            }
        )
    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('video')

class FileView(View):
    def get(self, request):
        files = File.objects.all()
        return render(request, 'file/file.html', {
            'files': files
        })

class CreateFileView(View):
    def get(self, request):
        form = FileForm()
        return render(request, 'file/create_file.html', {
            'form': form
        })

    def post(self, request):
        form = FileForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('file')

        return render(request, 'create_file.html', {
            'form': form
        })

class PhotoView(View):
    def get(self, request):
        photos = Photo.objects.all()
        return render(request, 'photo/photo.html', {
            'photos': photos
        })


class CreatePhotoView(View):
    def get(self, request):
        form = PhotoForm()
        return render(request, 'photo/create_photo.html', {
            'form': form
        })

    def post(self, request):
        form = PhotoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('photo')

        return render(request, 'photo/create_photo.html', {
            'form': form
        })
