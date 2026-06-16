from rest_framework import serializers
from .models import Payment, Course, Profile, Lesson, Enrollment, Review
from django.contrib.auth.models import User


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'role', 'bio', 'avatar_url', 'phone_number', 'created_at']
        read_only_fields = ['id', 'created_at']

class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(read_only=True)
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'profile']

class CourseSerializer(serializers.ModelSerializer):
    instructor = UserSerializer(read_only=True)
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'instructor', 'price', 'category', 'level', 'created_at', 'updated_at', 'is_published']
        read_only_fields = ['id', 'created_at', 'updated_at']

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id', 'title', 'description', 'course', 'video_url', 'order', 'created_at']
        read_only_fields = ['id', 'created_at']

class EnrollmentSerializer(serializers.ModelSerializer):
    student = UserSerializer(read_only=True)
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'enrolled_at', 'completed', 'progress']
        read_only_fields = ['id', 'enrolled_at']

class ReviewSerializer(serializers.ModelSerializer):
    student = UserSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ['id', 'student', 'course', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']

class PaymentSerializer(serializers.ModelSerializer):
    enrollment = EnrollmentSerializer(read_only=True)
    class Meta:
        model = Payment
        fields = ['id', 'enrollment', 'amount', 'payment_method', 'status', 'transaction_id', 'created_at']
        read_only_fields = ['id', 'created_at']