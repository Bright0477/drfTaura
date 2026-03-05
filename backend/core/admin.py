from django.contrib import admin
from .models import Book, Profile


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "owner", "is_published", "created_at")
    list_filter = ("is_published", "created_at")
    search_fields = ("title", "author", "description")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "display_name", "created_at")
    search_fields = ("display_name", "user__username", "user__email")
