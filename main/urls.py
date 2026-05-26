from django.urls import path
from .views import (
    ProfessionListAPIView, ProfessionCreateAPIView,
    TeacherListCreateAPIView, StudentListAPIView,
    StudentRetrieveUpdateDestroyAPIView, GroupDestroyAPIView,
    PaymentListCreateAPIView
)

urlpatterns = [
    # Profession
    path('professions/', ProfessionListAPIView.as_view(), name='profession-list'),
    path('professions/create/', ProfessionCreateAPIView.as_view(), name='profession-create'),

    # Teacher
    path('teachers/', TeacherListCreateAPIView.as_view(), name='teacher-list-create'),

    # Student
    path('students/', StudentListAPIView.as_view(), name='student-list'),
    path('students/<int:pk>/', StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-detail'),

    # Group
    path('groups/<int:pk>/delete/', GroupDestroyAPIView.as_view(), name='group-delete'),

    # Payment
    path('payments/', PaymentListCreateAPIView.as_view(), name='payment-list-create'),
]