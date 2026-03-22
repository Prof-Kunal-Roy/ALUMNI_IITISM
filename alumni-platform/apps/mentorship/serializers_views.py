from rest_framework import serializers, viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import MentorshipProgram, Session, Review


class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')


class MentorshipProgramSerializer(serializers.ModelSerializer):
    sessions = SessionSerializer(many=True, read_only=True)
    mentor_name = serializers.CharField(source='mentor.get_full_name', read_only=True)
    mentee_name = serializers.CharField(source='mentee.get_full_name', read_only=True)
    goals = serializers.SerializerMethodField()
    
    class Meta:
        model = MentorshipProgram
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def get_goals(self, obj):
        return obj.get_goals()


class ReviewSerializer(serializers.ModelSerializer):
    reviewer_name = serializers.CharField(source='reviewer.get_full_name', read_only=True)
    
    class Meta:
        model = Review
        fields = '__all__'
        read_only_fields = ('id', 'created_at')


class MentorshipProgramViewSet(viewsets.ModelViewSet):
    queryset = MentorshipProgram.objects.all()
    serializer_class = MentorshipProgramSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """List all mentorship programs"""
        queryset = MentorshipProgram.objects.filter(
            models.Q(mentor=request.user) | models.Q(mentee=request.user)
        )
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):
        """Create a new mentorship program"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_mentees(self, request):
        """Get all my mentees"""
        programs = MentorshipProgram.objects.filter(
            mentor=request.user,
            status='active'
        )
        serializer = self.get_serializer(programs, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_mentors(self, request):
        """Get all my mentors"""
        programs = MentorshipProgram.objects.filter(
            mentee=request.user,
            status='active'
        )
        serializer = self.get_serializer(programs, many=True)
        return Response(serializer.data)


class SessionViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
    permission_classes = [IsAuthenticated]
    
    def list(self, request):
        """List all sessions for user"""
        from django.db.models import Q
        queryset = Session.objects.filter(
            Q(program__mentor=request.user) | Q(program__mentee=request.user)
        ).order_by('-scheduled_date')
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def confirm(self, request, pk=None):
        """Confirm session attendance"""
        session = self.get_object()
        user = request.user
        
        if session.program.mentor == user:
            session.mentor_confirmed = True
        elif session.program.mentee == user:
            session.mentee_confirmed = True
        else:
            return Response(
                {'error': 'Not authorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        session.save()
        return Response(self.get_serializer(session).data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def complete(self, request, pk=None):
        """Mark session as completed"""
        session = self.get_object()
        
        if session.program.mentor != request.user:
            return Response(
                {'error': 'Only mentor can complete session'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        session.status = 'completed'
        session.save()
        
        # Update program stats
        program = session.program
        program.total_sessions_completed += 1
        program.total_hours += session.duration_minutes // 60
        program.save()
        
        return Response(self.get_serializer(session).data)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
    
    def create(self, request):
        """Create a new review"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(reviewer=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
