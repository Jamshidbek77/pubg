from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Audio, Video, File, Photo
from .forms import AudioForm, VideoForm, FileForm, PhotoForm


class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')


# ---------- AUDIO ----------
class AudioView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'audio/audio.html', {'audios': Audio.objects.all()})


class DetailAudioView(View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(request, 'audio/detail_audio.html', {'audio': audio})


class CreateAudioView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'audio/create_audio.html', {'form': AudioForm()})

    def post(self, request):
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('audio')
        return render(request, 'audio/create_audio.html', {'form': form})


class DeleteAudioView(LoginRequiredMixin, View):
    def get(self, request, pk):
        audio = get_object_or_404(Audio, pk=pk)
        return render(request, 'audio/delete_audio.html', {'audio': audio})

    def post(self, request, pk):
        get_object_or_404(Audio, pk=pk).delete()
        return redirect('audio')


# ---------- VIDEO ----------
class VideoView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'video/videos.html', {'videos': Video.objects.all()})


class DetailVideoView(View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(request, 'video/detail_video.html', {'video': video})


class CreateVideoView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'video/create_video.html', {'form': VideoForm()})

    def post(self, request):
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('video')
        return render(request, 'video/create_video.html', {'form': form})


class DeleteVideoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        video = get_object_or_404(Video, pk=pk)
        return render(request, 'video/delete_video.html', {'video': video})

    def post(self, request, pk):
        get_object_or_404(Video, pk=pk).delete()
        return redirect('video')


# ---------- FILE ----------
class FileView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'file/file.html', {'files': File.objects.all()})


class DetailFileView(View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        return render(request, 'file/detail_file.html', {'file': file})


class CreateFileView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'file/create_file.html', {'form': FileForm()})

    def post(self, request):
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('file')
        return render(request, 'file/create_file.html', {'form': form})


class DeleteFileView(LoginRequiredMixin, View):
    def get(self, request, pk):
        file = get_object_or_404(File, pk=pk)
        return render(request, 'file/delete_file.html', {'file': file})

    def post(self, request, pk):
        get_object_or_404(File, pk=pk).delete()
        return redirect('file')


# ---------- PHOTO ----------
class PhotoView(View):
    def get(self, request):
        return render(request, 'photo/photo.html', {'photos': Photo.objects.all()})


class DetailPhotoView(View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return render(request, 'photo/detail_photo.html', {'photo': photo})


class CreatePhotoView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'photo/create_photo.html', {'form': PhotoForm()})

    def post(self, request):
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('photo')
        return render(request, 'photo/create_photo.html', {'form': form})


class DeletePhotoView(LoginRequiredMixin, View):
    def get(self, request, pk):
        photo = get_object_or_404(Photo, pk=pk)
        return render(request, 'photo/delete_photo.html', {'photo': photo})

    def post(self, request, pk):
        get_object_or_404(Photo, pk=pk).delete()
        return redirect('photo')