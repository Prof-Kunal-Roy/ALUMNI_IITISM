from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, OTP
from django.utils import timezone
from datetime import timedelta
import random

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'date_joined')
        read_only_fields = ('id', 'date_joined')


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    expertise = serializers.SerializerMethodField()
    
    class Meta:
        model = UserProfile
        fields = ('id', 'user', 'user_type', 'bio', 'headline', 'company', 'position', 
                  'years_experience', 'batch_year', 'department', 'expertise', 'location', 
                  'timezone', 'phone', 'verified', 'avatar_url', 'linkedin_url', 'created_at', 'updated_at')
        read_only_fields = ('id', 'verified', 'created_at', 'updated_at')
    
    def get_expertise(self, obj):
        return obj.get_expertise()


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150, required=False)
    last_name = serializers.CharField(max_length=150, required=False)
    user_type = serializers.ChoiceField(choices=['mentor', 'mentee', 'admin'])
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['email'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
        )
        
        UserProfile.objects.create(
            user=user,
            user_type=validated_data['user_type']
        )
        
        return user


class OTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6, min_length=6)


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    
    def create(self, validated_data):
        email = validated_data['email']
        otp_code = str(random.randint(100000, 999999))
        expires_at = timezone.now() + timedelta(minutes=10)
        
        otp = OTP.objects.create(
            user_email=email,
            otp_code=otp_code,
            expires_at=expires_at
        )
        
        return otp
