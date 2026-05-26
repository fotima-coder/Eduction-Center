from rest_framework import serializers
from .models import Profession, Teacher, Group, Student, Payment

class ProfessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profession
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    profession = serializers.StringRelatedField()

    class Meta:
        model = Teacher
        fields = '__all__'

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    groups = GroupSerializer(many=True, read_only=True) # Nested Serializer

    class Meta:
        model = Student
        fields = '__all__'

class PaymentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'

class PaymentListSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField()
    group = serializers.StringRelatedField()

    class Meta:
        model = Payment
        fields = '__all__'