from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from unfold.admin import ModelAdmin
from features.users.models import User


@admin.register(User)
class UserAdmin(ModelAdmin, BaseUserAdmin):
    list_display  = ["email", "full_name", "role", "is_active", "created_at"]
    list_filter   = ["role", "is_active", "is_staff"]
    search_fields = ["email", "first_name", "last_name"]
    ordering      = ["-created_at"]

    fieldsets = (
        (None,           {"fields": ("email", "password")}),
        ("Informations", {"fields": ("first_name", "last_name", "role")}),
        ("Accès",        {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Dates",        {"fields": ("last_login", "created_at")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email", "first_name", "last_name", "role", "password1", "password2")}),
    )
    readonly_fields = ["created_at", "last_login"]
