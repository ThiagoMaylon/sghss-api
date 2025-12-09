from rest_framework.routers import DefaultRouter
from .views import PacienteViewSet, MedicoViewSet, ConsultaViewSet

router = DefaultRouter()
router.register(r"pacientes", PacienteViewSet, basename="paciente")
router.register(r"medicos", MedicoViewSet, basename="medico")
router.register(r"consultas", ConsultaViewSet, basename="consulta")

urlpatterns = router.urls
