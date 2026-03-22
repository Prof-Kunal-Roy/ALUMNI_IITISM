from django.db import models
from django.contrib.auth.models import User
import json

class UserProfile(models.Model):
    USER_TYPE_CHOICES = [
        ('mentor', 'Mentor'),
        ('mentee', 'Mentee'),
        ('admin', 'Admin'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='mentee')
    bio = models.TextField(blank=True, null=True)
    headline = models.CharField(max_length=255, blank=True, null=True)
    company = models.CharField(max_length=255, blank=True, null=True)
    position = models.CharField(max_length=255, blank=True, null=True)
    years_experience = models.IntegerField(default=0)
    batch_year = models.IntegerField(blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    expertise = models.TextField(default='[]')  # JSON array
    location = models.CharField(max_length=255, blank=True, null=True)
    timezone = models.CharField(max_length=50, default='UTC')
    phone = models.CharField(max_length=20, blank=True, null=True)
    verified = models.BooleanField(default=False)
    avatar_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.first_name or self.user.username} - {self.user_type}"
    
    def get_expertise(self):
        try:
            return json.loads(self.expertise)
        except:
            return []
    
    def set_expertise(self, skills):
        self.expertise = json.dumps(skills)


class OTP(models.Model):
    user_email = models.EmailField()
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)
    expires_at = models.DateTimeField()
    
    def __str__(self):
        return f"{self.user_email} - {self.otp_code}"
    
    class Meta:
        db_table = 'users_otp'
