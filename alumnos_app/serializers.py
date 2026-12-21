from rest_framework import serializers
from .models import Alumno, AsignaturaSemestre


class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = '__all__'


class AsignaturaSemestreSerializer(serializers.ModelSerializer):
    class Meta:
        model = AsignaturaSemestre
        fields = '__all__'