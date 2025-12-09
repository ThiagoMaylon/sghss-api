from rest_framework import serializers
from .models import Paciente, Medico, Consulta
from django.utils import timezone

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = "__all__"
        read_only_fields = ("criado_em", "atualizado_em")


class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = "__all__"
        read_only_fields = ("criado_em",)


class ConsultaSerializer(serializers.ModelSerializer):
    paciente = serializers.PrimaryKeyRelatedField(queryset=Paciente.objects.all())
    medico = serializers.PrimaryKeyRelatedField(queryset=Medico.objects.all())

    class Meta:
        model = Consulta
        fields = "__all__"
        read_only_fields = ("criado_em",)

    def validate_data_hora(self, value):
        if value < timezone.now():
            raise serializers.ValidationError("A data/hora da consulta deve ser no futuro.")
        return value
