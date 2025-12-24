from rest_framework import viewsets
from django.shortcuts import render
from .models import Grade, Student, Subject, School
from .serializers import GradeSerializer, StudentSerializer, SubjectSerializer, SchoolSerializer

class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    serializer_class = SchoolSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all().order_by('-date')
    serializer_class = GradeSerializer

def home(request):
    return render(request, 'diary/home.html')
