from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from .models import Paciente, Medico, Consulta
from django.utils import timezone
from datetime import timedelta

class BasicAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.paciente = Paciente.objects.create(nome="Teste", cpf="000.000.000-00", data_nascimento="2000-01-01")
        self.medico = Medico.objects.create(nome="Dr Teste", crm="CRM000", especialidade="Geral")

    def test_create_paciente(self):
        data = {"nome":"Fulano","cpf":"111.111.111-11","data_nascimento":"1995-05-05"}
        resp = self.client.post("/api/pacientes/", data, format="json")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)

    def test_create_consulta_future(self):
        dt = timezone.now() + timedelta(days=2)
        data = {"paciente": self.paciente.id, "medico": self.medico.id, "data_hora": dt.isoformat(), "motivo":"Check"}
        resp = self.client.post("/api/consultas/", data, format="json")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
