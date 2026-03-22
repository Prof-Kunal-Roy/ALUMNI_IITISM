from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import json

class MentorshipProgram(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    PROGRAM_TYPES = [
        ('student_excellence', 'Student Excellence'),
        ('career_accelerator', 'Career Accelerator'),
        ('leadership', 'Leadership Mentorship'),
    ]
    
    mentor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mentoring')
    mentee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mentored_by')
    program_type = models.CharField(max_length=50, choices=PROGRAM_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    goals = models.TextField(default='[]')  # JSON array
    
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField(blank=True, null=True)
    expected_duration_months = models.IntegerField(default=3)
    
    total_sessions_planned = models.IntegerField(default=0)
    total_sessions_completed = models.IntegerField(default=0)
    total_hours = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('mentor', 'mentee', 'program_type')
        db_table = 'mentorship_programs'
    
    def __str__(self):
        return f"{self.mentor.get_full_name()} mentoring {self.mentee.get_full_name()}"
    
    def get_goals(self):
        try:
            return json.loads(self.goals)
        except:
            return []


class Session(models.Model):
    MEETING_TYPES = [
        ('video', 'Video Call'),
        ('phone', 'Phone Call'),
        ('in_person', 'In Person'),
        ('async', 'Asynchronous'),
    ]
    
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
    
    program = models.ForeignKey(MentorshipProgram, on_delete=models.CASCADE, related_name='sessions')
    scheduled_date = models.DateTimeField()
    duration_minutes = models.IntegerField(default=60)
    
    meeting_type = models.CharField(max_length=20, choices=MEETING_TYPES, default='video')
    meeting_link = models.URLField(blank=True, null=True)
    
    notes = models.TextField(blank=True, null=True)
    mentor_notes = models.TextField(blank=True, null=True)
    mentee_notes = models.TextField(blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    
    mentor_confirmed = models.BooleanField(default=False)
    mentee_confirmed = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'mentorship_sessions'
        ordering = ['-scheduled_date']
    
    def __str__(self):
        return f"Session {self.id} - {self.program}"


class Review(models.Model):
    program = models.ForeignKey(MentorshipProgram, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    comment = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'mentorship_reviews'
        unique_together = ('program', 'reviewer')
    
    def __str__(self):
        return f"Review for {self.program} by {self.reviewer.get_full_name()}"
