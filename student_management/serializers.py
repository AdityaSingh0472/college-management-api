from rest_framework import serializers
from .models import Student, College


class CollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = College
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):

    def validate_email(self, value):
        if "@" not in value:
            raise serializers.ValidationError("Invalid email format")
        return value

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Phone must contain only digits")
        if len(value) != 10:
            raise serializers.ValidationError("Phone number must be 10 digits")
        return value

    class Meta:
        model = Student
        fields = '__all__'