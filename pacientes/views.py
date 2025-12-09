from rest_framework import viewsets, filters
from .models import Paciente, Medico, Consulta
from .serializers import PacienteSerializer, MedicoSerializer, ConsultaSerializer

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["nome", "cpf", "telefone"]


class MedicoViewSet(viewsets.ModelViewSet):
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["nome", "crm", "especialidade"]


class ConsultaViewSet(viewsets.ModelViewSet):
    queryset = Consulta.objects.select_related("paciente", "medico").all()
    serializer_class = ConsultaSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["paciente__nome", "medico__nome", "motivo"]
