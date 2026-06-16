from rest_framework.viewsets import ModelViewSet
from .models import Profile, Course, Lesson, Enrollment, Review, Payment
from .serializers import (
    ProfileSerializer, CourseSerializer, LessonSerializer,
    EnrollmentSerializer, ReviewSerializer, PaymentSerializer
)
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class ProfileViewSet(ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'level', 'instructor']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'price']
    ordering = ['-created_at']

    def perform_create(self, serializer):
        serializer.save(instructor=self.request.user)

    @action(detail=True, methods=['post'])
    def enroll(self, request, pk=None):
        course = self.get_object()
        student = request.user
        enrollment, created = Enrollment.objects.get_or_create(student=student, course=course)
        if created:
            return Response({'status': 'Enrolled successfully'}, status=status.HTTP_201_CREATED)
        else:
            return Response({'status': 'Already enrolled'}, status=status.HTTP_400_BAD_REQUEST)
        
class LessonViewSet(ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

class EnrollmentViewSet(ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        course = self.get_object()
        student = request.user
        rating = request.data.get('rating')
        comment = request.data.get('comment', '')
        review, created = Review.objects.update_or_create(
            student=student,
            course=course,
            defaults={'rating': rating, 'comment': comment}
        )
        serializer = ReviewSerializer(review)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)

class PaymentViewSet(ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer