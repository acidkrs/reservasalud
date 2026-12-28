"""Pruebas unitarias de los casos de uso: sin base de datos, sin red, sin reloj real."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes
LUNES_10 = "2026-11-30T10:00:00"
INICIO = datetime.fromisoformat(LUNES_10)


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


# --- Reservar ------------------------------------------------------------------------------


def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)

    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)

    assert reservar("B", "600111333", "dermatologia", LUNES_10).profesional.id == 5


def test_sin_profesionales_libres_no_reserva_ni_avisa(reservar, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)
    espia.enviados.clear()

    with pytest.raises(SinDisponibilidad, match="No hay profesionales libres"):
        reservar("C", "600111444", "dermatologia", LUNES_10)

    assert espia.enviados == []


@pytest.mark.parametrize(
    ("paciente", "telefono", "especialidad", "inicio", "mensaje"),
    [
        ("A", "600111222", "traumatologia", LUNES_10, "Especialidad desconocida"),
        ("", "600111222", "dermatologia", LUNES_10, "Faltan datos del paciente"),
        ("A", "60011122", "dermatologia", LUNES_10, "Teléfono no válido"),
        ("A", "600111222", "dermatologia", "mañana", "Fecha no válida"),
        ("A", "600111222", "dermatologia", "2026-11-23T08:45:00", "reservar en el pasado"),
        ("A", "600111222", "dermatologia", "2026-11-28T10:00:00", "no abre en fin de semana"),
        ("A", "600111222", "dermatologia", "2026-11-30T10:07:00", "cada 15 minutos"),
        ("A", "600111222", "dermatologia", "2026-11-30T07:45:00", "Fuera del horario"),
        ("A", "600111222", "dermatologia", "2026-11-30T19:45:00", "Fuera del horario"),
    ],
    ids=[
        "especialidad desconocida",
        "paciente vacio",
        "telefono corto",
        "fecha ilegible",
        "fecha pasada",
        "sabado",
        "minuto 07",
        "07:45",
        "19:45",
    ],
)
def test_solicitud_no_valida_no_reserva_ni_avisa(
    reservar, repo, espia, paciente, telefono, especialidad, inicio, mensaje
):
    with pytest.raises(DatosNoValidos, match=mensaje):
        reservar(paciente, telefono, especialidad, inicio)

    assert repo.obtener(1) is None
    assert espia.enviados == []


# --- Cancelar ------------------------------------------------------------------------------


@pytest.fixture
def cita(reservar, espia):
    """Una cita ya reservada para el lunes a las 10:00, con el buzón de avisos vacío."""
    reservada = reservar("Paciente Uno", "600111222", "dermatologia", LUNES_10)
    espia.enviados.clear()
    return reservada


@pytest.mark.parametrize(
    "antelacion",
    [timedelta(hours=24, minutes=1), timedelta(hours=24)],
    ids=["24 h y 1 min", "24 h exactas"],
)
def test_cancelar_con_24_horas_o_mas_se_permite_y_avisa(repo, espia, cita, antelacion):
    cancelar = CancelarCita(repo, espia, RelojFijo(INICIO - antelacion))

    cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "cancelada"
    assert espia.enviados == [
        (
            "600111222",
            "Cita cancelada",
            "ReservaSalud: se ha cancelado su cita de dermatologia"
            " del 30/11/2026 a las 10:00. Ref. 1",
        )
    ]


@pytest.mark.parametrize(
    ("momento", "mensaje"),
    [
        (INICIO - timedelta(hours=23, minutes=59), "24 horas de antelación"),
        (INICIO + timedelta(minutes=1), "ya ha pasado"),
    ],
    ids=["23 h y 59 min", "cita pasada"],
)
def test_cancelar_tarde_se_rechaza_y_no_avisa(repo, espia, cita, momento, mensaje):
    cancelar = CancelarCita(repo, espia, RelojFijo(momento))

    with pytest.raises(OperacionNoPermitida, match=mensaje):
        cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "activa"
    assert espia.enviados == []


def test_cancelar_dos_veces_se_rechaza(repo, espia, cita):
    cancelar = CancelarCita(repo, espia, RelojFijo(AHORA))
    cancelar(cita.id)

    with pytest.raises(OperacionNoPermitida, match="ya estaba cancelada"):
        cancelar(cita.id)

    assert len(espia.enviados) == 1  # solo el aviso de la primera cancelación


def test_cancelar_cita_inexistente(repo, espia):
    cancelar = CancelarCita(repo, espia, RelojFijo(AHORA))

    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        cancelar(99)

    assert espia.enviados == []


# --- Historial -----------------------------------------------------------------------------


def test_historial_ignora_los_espacios_y_ordena_por_fecha(reservar, repo):
    reservar("A", "600111222", "dermatologia", "2026-11-30T12:00:00")
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)

    citas = ConsultarHistorial(repo)("600 111 222")

    assert [c.id for c in citas] == [2, 1]
