from rest_framework import viewsets, generics, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Student, Subject, Result
from .serializers import (
    StudentSerializer, StudentDetailSerializer,
    SubjectSerializer, ResultCreateSerializer, ResultSerializer, ResultForStudentSerializer
)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('id')
    serializer_class = StudentSerializer

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return StudentDetailSerializer
        return StudentSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all().order_by('id')
    serializer_class = SubjectSerializer
    http_method_names = ['get', 'post', 'head']


class ResultViewSet(viewsets.ModelViewSet):
    queryset = Result.objects.select_related('student', 'subject').all().order_by('id')
    serializer_class = ResultCreateSerializer

    def get_serializer_class(self):
        # list and retrieve show subject nested
        if self.action in ['list', 'retrieve']:
            return ResultSerializer
        return ResultCreateSerializer

    def create(self, request, *args, **kwargs):
        # Allow creation with student id, subject id, marks
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        # Ensure unique_together behavior will be enforced by model
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)


# Student result by roll endpoint (as function-based view)
from rest_framework.views import APIView

class StudentByRollAPIView(APIView):
    def get(self, request, roll):
        student = get_object_or_404(Student, roll=roll)
        serializer = StudentDetailSerializer(student)
        return Response(serializer.data)
