"""Caracterización de la cancelación, el historial y las especialidades."""

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cancelar_con_antelacion_devuelve_204_y_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    cita = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat())).json()
    buzon_sms.limpiar()  # descarta el SMS de la reserva

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 204
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita cancelada",
            "texto": (
                f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y}"
                " a las 10:00. Ref. 1"
            ),
        }
    ]


def test_cancelar_dos_veces_devuelve_409_sin_otro_sms(cliente, buzon_sms):
    cita = cliente.post("/citas", json=solicitud()).json()
    cliente.delete(f"/citas/{cita['id']}")
    buzon_sms.limpiar()

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}
    assert buzon_sms.mensajes() == []


def test_cancelar_cita_inexistente_devuelve_404_sin_sms(cliente, buzon_sms):
    r = cliente.delete("/citas/999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}
    assert buzon_sms.mensajes() == []


def test_cita_cancelada_libera_el_hueco(cliente):
    primera = cliente.post("/citas", json=solicitud()).json()
    cliente.delete(f"/citas/{primera['id']}")

    r = cliente.post("/citas", json=solicitud())

    # Si el hueco siguiera ocupado, la cita iría a la segunda profesional.
    assert r.status_code == 201
    assert r.json()["profesional"] == primera["profesional"] == "Dr. Pablo Santos"


def test_historial_ordenado_por_fecha_y_con_estado(cliente):
    tarde = dia_laborable(hora=12)
    pronto = dia_laborable(hora=9)
    # Se reserva primero la cita más tardía para comprobar que ordena por fecha, no por id.
    cliente.post("/citas", json=solicitud(inicio=tarde.isoformat()))
    cliente.post("/citas", json=solicitud(inicio=pronto.isoformat()))
    cliente.delete("/citas/1")

    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    assert r.json() == [
        {
            "id": 2,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": pronto.isoformat(),
            "fin": pronto.replace(minute=30).isoformat(),
            "estado": "activa",
        },
        {
            "id": 1,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": tarde.isoformat(),
            "fin": tarde.replace(minute=30).isoformat(),
            "estado": "cancelada",
        },
    ]


def test_historial_de_paciente_sin_citas_es_una_lista_vacia(cliente):
    cliente.post("/citas", json=solicitud())  # cita de otro paciente

    r = cliente.get("/pacientes/+34600999888/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_devuelve_las_tres_con_su_duracion(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200
    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
