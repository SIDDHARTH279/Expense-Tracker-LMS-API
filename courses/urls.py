from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfileViewSet, CourseViewSet, EnrollmentViewSet, ReviewViewSet, LessonViewSet,PaymentViewSet

router = DefaultRouter()
router.register(r'profiles', ProfileViewSet, basename='profile')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')
router.register(r'reviews', ReviewViewSet, basename='review')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'payments', PaymentViewSet, basename='payment')


urlpatterns = [
    path('', include(router.urls))
]
