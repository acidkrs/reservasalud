"""Caracterización del horario: partición de equivalencia y valores límite de la hora de inicio."""

from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto"),
    [(8, 0), (8, 15), (12, 30), (19, 15), (19, 30)],
    ids=["08:00", "08:15", "12:30", "19:15", "19:30"],
)
def test_hora_dentro_del_horario_se_acepta(cliente, hora, minuto):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 201
    assert r.json()["inicio"] == inicio.isoformat()


@pytest.mark.parametrize(
    ("hora", "minuto", "detalle"),
    [
        (6, 0, "Fuera del horario de consulta"),
        (7, 45, "Fuera del horario de consulta"),
        (19, 45, "Fuera del horario de consulta"),
        (21, 0, "Fuera del horario de consulta"),
        (10, 7, "Las citas empiezan cada 15 minutos"),
    ],
    ids=["06:00", "07:45", "19:45", "21:00", "10:07"],
)
def test_hora_no_permitida_devuelve_422_sin_sms(cliente, buzon_sms, hora, minuto, detalle):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


@pytest.mark.parametrize("dia", [5, 6], ids=["sabado", "domingo"])
def test_fin_de_semana_devuelve_422_sin_sms(cliente, buzon_sms, dia):
    laborable = dia_laborable(dias_vista=14)
    inicio = laborable + timedelta(days=dia - laborable.weekday())

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}
    assert buzon_sms.mensajes() == []


def test_cardiologia_a_las_19_30_se_acepta_y_termina_a_las_20_15(cliente):
    # El horario solo limita la hora de inicio: nadie comprueba a qué hora termina la cita.
    # Se fija tal como está hoy.
    inicio = dia_laborable(hora=19, minuto=30)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
