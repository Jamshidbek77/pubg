from .models import Audio,Video,File,Photo
from import_export import admin as ie_admin
from django.contrib import admin

@admin.register(Audio)
class AudioAdmin(ie_admin.ImportExportModelAdmin):
    list_display = ('title', 'audio',)

@admin.register(Video)
class VideoAdmin(ie_admin.ImportExportModelAdmin):
    list_display = ('title', 'video',)
@admin.register(File)
class FileAdmin(ie_admin.ImportExportModelAdmin):
    list_display = ('title', 'file',)

@admin.register(Photo)
class PhotoAdmin(ie_admin.ImportExportModelAdmin):
    list_display = ('title', 'photo',)
