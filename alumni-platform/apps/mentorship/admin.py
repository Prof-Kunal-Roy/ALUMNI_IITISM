from django.contrib import admin
from .models import MentorshipProgram, Session, Review

@admin.register(MentorshipProgram)
class MentorshipProgramAdmin(admin.ModelAdmin):
    list_display = ('title', 'mentor', 'mentee', 'program_type', 'status')
    list_filter = ('status', 'program_type', 'created_at')
    search_fields = ('title', 'mentor__email', 'mentee__email')

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'program', 'scheduled_date', 'status')
    list_filter = ('status', 'meeting_type', 'scheduled_date')
    search_fields = ('program__title',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('program', 'reviewer', 'rating')
    list_filter = ('rating', 'created_at')
