from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, SubjectViewSet, ResultViewSet, StudentByRollAPIView

router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'results', ResultViewSet, basename='result')

urlpatterns = [
    path('api/', include(router.urls)),
    # student by roll
    path('api/students/roll/<str:roll>/result/', StudentByRollAPIView.as_view(), name='student-by-roll'),
]
