"""Caracterización de la reserva: fija lo que POST /citas hace hoy."""

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_hora_ocupada_asigna_el_siguiente_profesional(cliente):
    primera = cliente.post("/citas", json=solicitud())
    segunda = cliente.post("/citas", json=solicitud())

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dr. Pablo Santos"
    assert segunda.json()["profesional"] == "Dra. Elena Vidal"


def test_sin_profesionales_libres_devuelve_409_sin_sms(cliente, buzon_sms):
    cliente.post("/citas", json=solicitud())
    cliente.post("/citas", json=solicitud())

    r = cliente.post("/citas", json=solicitud())

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2  # solo los de las dos primeras reservas


def test_telefono_con_espacios_se_normaliza(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))

    assert r.status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == "34600111222@sms.reservasalud.test"


def test_texto_exacto_del_sms_de_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert buzon_sms.mensajes()[0]["texto"] == (
        f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las 10:00"
        " con Dr. Pablo Santos. Ref. 1"
    )


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "60011122"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "mañana a las diez"}, "Fecha no válida"),
        ({"inicio": "2020-01-07T10:00:00"}, "No se puede reservar en el pasado"),
    ],
    ids=[
        "especialidad desconocida",
        "paciente vacio",
        "telefono corto",
        "telefono con guiones",
        "fecha ilegible",
        "fecha pasada",
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_citas_solapadas_se_asignan_al_mismo_profesional(cliente):
    # Rareza conocida: solo se compara la hora de inicio, no la duración. La cita de las 10:00
    # dura 45 minutos, pero la de las 10:15 recae en la misma profesional.
    # Se fija tal como está hoy; la corrección va en un Issue aparte.
    a_las_10 = dia_laborable(hora=10)
    a_las_10_15 = dia_laborable(hora=10, minuto=15)

    primera = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=a_las_10.isoformat())
    )
    segunda = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=a_las_10_15.isoformat())
    )

    assert primera.json()["fin"] == a_las_10.replace(minute=45).isoformat()
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dra. Lucía Ferrer"
    assert segunda.json()["profesional"] == "Dra. Lucía Ferrer"
