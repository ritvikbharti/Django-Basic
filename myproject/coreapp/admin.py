from django.contrib import admin
from .models import Note
from django.contrib import admin
from .models import Announcement

admin.site.register(Note)


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "day", "created_at")
