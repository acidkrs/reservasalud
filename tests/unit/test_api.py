"""Pruebas de la capa HTTP con dobles: comprueban la traducción de errores a códigos de estado."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

SOLICITUD = {
    "paciente": "Paciente Uno",
    "telefono": "600111222",
    "especialidad": "dermatologia",
    "inicio": "2026-11-30T10:00:00",
}


@pytest.fixture
def cliente():
    deps = Dependencias(
        RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23, 9, 0))
    )
    return TestClient(crear_app(deps))


def test_reserva_valida_devuelve_201(cliente):
    r = cliente.post("/citas", json=SOLICITUD)

    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "profesional": "Dr. Pablo Santos",
        "especialidad": "dermatologia",
        "inicio": "2026-11-30T10:00:00",
        "fin": "2026-11-30T10:30:00",
    }


def test_datos_no_validos_devuelve_422(cliente):
    r = cliente.post("/citas", json=SOLICITUD | {"especialidad": "traumatologia"})

    assert (r.status_code, r.json()) == (422, {"detail": "Especialidad desconocida"})


def test_cita_inexistente_devuelve_404(cliente):
    r = cliente.delete("/citas/99")

    assert (r.status_code, r.json()) == (404, {"detail": "La cita no existe"})


def test_sin_disponibilidad_devuelve_409(cliente):
    cliente.post("/citas", json=SOLICITUD)
    cliente.post("/citas", json=SOLICITUD)

    r = cliente.post("/citas", json=SOLICITUD)

    assert (r.status_code, r.json()) == (409, {"detail": "No hay profesionales libres"})


def test_cancelar_y_ver_el_historial(cliente):
    cliente.post("/citas", json=SOLICITUD)

    assert cliente.delete("/citas/1").status_code == 204
    repetida = cliente.delete("/citas/1")

    assert (repetida.status_code, repetida.json()) == (
        409,
        {"detail": "La cita ya estaba cancelada"},
    )
    assert [c["estado"] for c in cliente.get("/pacientes/600111222/citas").json()] == ["cancelada"]
