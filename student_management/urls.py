from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, CollegeViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'colleges', CollegeViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

