from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.db.models import Q
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import MentorshipProgram, Session, Review
from rest_framework import serializers

# Serializers
class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = '__all__'

class MentorshipProgramSerializer(serializers.ModelSerializer):
    sessions = SessionSerializer(many=True, read_only=True)
    mentor_name = serializers.CharField(source='mentor.get_full_name', read_only=True)
    mentee_name = serializers.CharField(source='mentee.get_full_name', read_only=True)
    
    class Meta:
        model = MentorshipProgram
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    reviewer_name = serializers.CharField(source='reviewer.get_full_name', read_only=True)
    class Meta:
        model = Review
        fields = '__all__'

# ViewSets
class MentorshipProgramViewSet(viewsets.ModelViewSet):
    queryset = MentorshipProgram.objects.all()
    serializer_class = MentorshipProgramSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        queryset = MentorshipProgram.objects.filter(
            Q(mentor=request.user) | Q(mentee=request.user)
        )
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

class SessionViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        queryset = Session.objects.filter(
            Q(program__mentor=request.user) | Q(program__mentee=request.user)
        ).order_by('-scheduled_date')
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

# Router
router = DefaultRouter()
router.register(r'programs', MentorshipProgramViewSet, basename='program')
router.register(r'sessions', SessionViewSet, basename='session')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
]
