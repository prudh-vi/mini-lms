from django.urls import path
from .views import (
    CourseListCreateView,
    LessonListCreateView,
    AssignmentListCreateView,
    SubmissionCreateView
)

urlpatterns = [
    path('', CourseListCreateView.as_view(), name='courses'),
    path('lessons/', LessonListCreateView.as_view(), name='lessons'),
    path('assignments/', AssignmentListCreateView.as_view(), name='assignments'),
    path('submissions/', SubmissionCreateView.as_view(), name='submissions'),
]