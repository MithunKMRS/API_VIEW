from rest_framework import serializers
from rock.models import *

class StudentMSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields='__all__'