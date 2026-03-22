from django.contrib import admin
from .models import UserProfile, OTP

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type', 'company', 'verified')
    list_filter = ('user_type', 'verified', 'created_at')
    search_fields = ('user__email', 'user__first_name', 'company')

@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    list_display = ('user_email', 'is_used', 'created_at')
    list_filter = ('is_used', 'created_at')
