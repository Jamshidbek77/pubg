from django.db import models

class Video(models.Model):
    title = models.CharField(max_length=100)
    video = models.FileField(upload_to='videos', null=True, blank=True)
class Photo(models.Model):
    title = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos', null=True, blank=True)
class Audio(models.Model):
    title = models.CharField(max_length=100)
    audio = models.FileField(upload_to='audios', null=True, blank=True)
class File(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='files', null=True, blank=True)
