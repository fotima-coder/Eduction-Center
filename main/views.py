from rest_framework import generics
from .models import Profession, Teacher, Group, Student, Payment
from rest_framework.exceptions import ValidationError
from .serializers import *

class ProfessionListAPIView(generics.ListAPIView):
    queryset = Profession.objects.all()
    serializer_class = ProfessionSerializer

class ProfessionCreateAPIView(generics.CreateAPIView):
    queryset = Profession.objects.all()
    serializer_class = ProfessionSerializer


class TeacherListCreateAPIView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer


class StudentListAPIView(generics.ListAPIView):
    serializer_class = StudentSerializer

    def get_queryset(self):
        return Student.active_objects.all()

class StudentRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def perform_update(self, serializer):
        serializer.save()
        user = self.request.user if self.request.user.is_authenticated else "Anonymous User"
        print(f"\n[LOG] Student updated by {user}\n")


class GroupDestroyAPIView(generics.DestroyAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer

    def perform_destroy(self, instance):
        if instance.students.exists():
            raise ValidationError(
                {"xato": "Bu guruhda talabalar bor! Talabalari bor guruhni o'chirib bo'lmaydi."}
            )
        instance.delete()


class PaymentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Payment.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PaymentCreateSerializer
        return PaymentListSerializer # GET so'rovi uchun