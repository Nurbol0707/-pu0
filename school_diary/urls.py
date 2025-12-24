from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from diary.views import SchoolViewSet, StudentViewSet, SubjectViewSet, GradeViewSet, home
from rest_framework.schemas import get_schema_view
from drf_yasg.views import get_schema_view as swagger_view
from drf_yasg import openapi

router = routers.DefaultRouter()
router.register(r'schools', SchoolViewSet)
router.register(r'students', StudentViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'grades', GradeViewSet)

schema_view = swagger_view(
    openapi.Info(
        title="School Diary API",
        default_version='v1',
        description="Мектеп күндөлүгү API",
    ),
    public=True,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('', home),
]
