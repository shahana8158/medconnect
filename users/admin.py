from django.contrib import admin

# Register your models here.

from django.utils.html import format_html
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'phone', 'profile_pic_preview')
    list_filter = ('role', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone')
    ordering = ('username',)

    fieldsets = (
        ("Login Info", {
            'fields': ('username', 'password')
        }),
        ("Personal Info", {
            'fields': ('first_name', 'last_name', 'email', 'phone', 'role', 'profile_picture', 'profile_pic_preview')
        }),
        ("Address", {
            'fields': ('address_line1', 'city', 'state', 'pincode')
        }),
        ("Permissions", {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ("Important dates", {
            'fields': ('last_login', 'date_joined')
        }),
    )

    readonly_fields = ('profile_pic_preview',)

    def profile_pic_preview(self, obj):
        if obj.profile_picture:
            return format_html('<img src="{}" width="80" height="80" style="border-radius:50%;object-fit:cover;" />', obj.profile_picture.url)
        return "No image"
    profile_pic_preview.short_description = "Profile Picture Preview"
