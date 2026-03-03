from rest_framework import serializers
from tct.student.models import Student

class StudentSerializer(serializers.Serializer):
   id = serializers.IntegerField(read_only=True)
   name = serializers.CharField()
   email = serializers.EmailField()

class StudentCreateSerializer(serializers.Serializer):
   name = serializers.CharField()
   email = serializers.EmailField()


   def create(self, validated_data):
       return Student.objects.create(**validated_data)


class StudentUpdateSerializer(serializers.Serializer):
   name = serializers.CharField(max_length=100, required=False)
   email = serializers.EmailField(max_length=100, required=False)


   def update(self, instance, validated_data):
       instance.name = validated_data.get("name", instance.name)
       instance.email = validated_data.get("email", instance.email)
       instance.save()
       return instance
