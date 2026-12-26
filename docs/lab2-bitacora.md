# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

Identificador de clase: En el momento de realizar el laboratorio no disponía del código E0NN asignado por el profesor, por lo que he utilizado E232 para ejecutar el script scripts/verificar_lab2.sh y generar las evidencias. Cuando disponga del identificador correcto, lo sustituiré y volveré a generar las evidencias correspondientes.

Entorno de trabajo: Ubuntu 22.04 con Python 3.12.12 en un entorno virtual gestionado con uv, ya que la versión de Python que incluye el sistema por defecto es la 3.10.

### 0.2 Versiones del equipo

```text
$ python3 --version
Python 3.12.12
$ docker --version
Docker version 28.4.0, build d8eb465
$ docker compose version
Docker Compose version v2.21.0
$ make --version | head -1
GNU Make 4.3
$ docker ps -a --filter name=oralab-26ai
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
$ docker info --format '{{.OperatingSystem}}'
Ubuntu 22.04.1 LTS
```

El Makefile utiliza docker compose, con espacio. Esta sintaxis corresponde a Docker Compose v2, concretamente a la versión v2.21.0 instalada en mi entorno. La versión 1.29.2 utiliza el comando docker-compose, con guion.

`make arrancar` fallaría porque el Makefile utiliza la sintaxis de Docker Compose v2. Por tanto, sería necesario instalar Docker Compose v2.

`docker ps` no devuelve ningún resultado porque no existe ningún contenedor con ese nombre en el entorno Docker al que estoy conectado. Estoy trabajando desde Ubuntu 22.04 sobre WSL2, con Docker 28.4.0 y Docker Compose v2.21.0.

### A.7 Política de uso de IA

Lo que dice la guía (sección 4.5):

- Código copiado de una IA con las cuatro condiciones: «Si cumple las cuatro, puntúa con normalidad».
- Commits hechos por un agente: «Si una IA hace vuestros commits, perdéis el 35 % de la nota o 3 puntos, lo que sea mayor».

Creo que la diferencia está en lo que se quiere evaluar en la práctica. Puedes utilizar la IA para generar una función y aun así entender perfectamente lo que hace. En cambio, si dejas que un agente haga los commits, es más difícil saber si has sido tú quien ha decidido cómo organizar el trabajo, qué cambios hacer y cuándo hacerlos.

### B.2 Reserva de prueba y SMS

Evidencia E3: [E3_20261226T164234Z.txt](evidencias/lab2/E3_20261226T164234Z.txt) (reserva, historial y SMS en Mailpit). Puertos usados: 18000 (API) y 18025 (Mailpit), que son los que publica `compose.yaml`; la guía indica 8000 y 8025.

### B.3 Reglas de negocio

**reservar**

- Línea 69: Se admiten tres especialidades: cardiología (cardiologia), dermatología (dermatologia) y medicina general (medicina_general). → 422, «Especialidad desconocida»
- Línea 71: Los datos obligatorios son el nombre del paciente (paciente) y el teléfono (telefono). Se rechaza la reserva tanto si falta alguno de estos datos como si contiene una cadena vacía (""). → 422, «Faltan datos del paciente»
- Línea 74: El teléfono debe tener un mínimo de 9 cifras, sin contar los espacios ni el prefijo +. → 422, «Teléfono no válido»
- Línea 76: La fecha "29/12/2026" no es válida porque no sigue el formato ISO 8601 que espera datetime.fromisoformat(). Un ejemplo válido sería "2026-12-29T10:00:00". → 422, «Fecha no válida»
- Línea 80: La fecha y hora de la cita se comparan con la fecha y hora actuales del servidor (datetime.now()). Se rechaza cualquier reserva cuya fecha y hora sean anteriores a ese momento. → 422, «No se puede reservar en el pasado»
- Línea 82: Se rechazan las reservas para los sábados y domingos. → 422, «La consulta no abre en fin de semana»
- Línea 84: Las citas únicamente pueden empezar en los minutos 00, 15, 30 y 45 de cada hora. Además, los segundos deben ser exactamente 0. → 422, «Las citas empiezan cada 15 minutos»
- Línea 86: Las citas pueden empezar entre las 08:00 y las 19:30, ambas horas incluidas. Por tanto, se permite reservar tanto a las 08:00 como a las 19:30 en punto. → 422, «Fuera del horario de consulta»
- Líneas 99 a 111: Se devuelve el mensaje «No hay profesionales libres» cuando todos los profesionales de la especialidad solicitada tienen una cita activa con la misma fecha y hora de inicio, o cuando no hay profesionales de esa especialidad. → 409, «No hay profesionales libres»
  - Si la Dra. Ferrer tiene una cita de 10:00 a 10:45, el código no la considera ocupada a las 10:15, porque únicamente compara si las horas de inicio coinciden, sin comprobar la duración de las citas.

**cancelar**

- Línea 149: Se devuelve un error 404 cuando no existe ninguna cita con el identificador proporcionado. → 404, «La cita no existe»
- Línea 151: La cita debe tener el estado activa para poder cancelarse. Si tiene cualquier otro estado, se rechaza la cancelación. → 409, «La cita ya estaba cancelada»
- Línea 153: Se rechaza la cancelación de aquellas citas cuya fecha y hora de inicio sean anteriores a la fecha y hora actuales del servidor. → 409, «La cita ya ha pasado»
- Línea 155: La cancelación debe realizarse con un mínimo de 24 horas de antelación. Si faltan exactamente 24 horas, sí se permite cancelar, ya que la condición utiliza el operador < y no <=. → 409, «Solo se puede cancelar con 24 horas de antelación»

### B.4 Mapa de componentes

Hay tres flechas rojas, todas ellas salen de ServicioCitas y representan sus dependencias externas: PostgreSQL, el servidor SMTP (Mailpit) y el reloj del sistema.

Aunque la regla del fin de semana no necesita consultar la base de datos, el constructor de ServicioCitas intenta conectarse a PostgreSQL y crear las tablas. Si PostgreSQL no está disponible, no se puede instanciar el objeto ni ejecutar esas validaciones. Esto supone un problema de acoplamiento entre la lógica de negocio y la infraestructura.

El resultado de la prueba dependería del momento en el que se ejecute. Una fecha que hoy es válida podría estar en el pasado cuando se vuelva a ejecutar la misma prueba, haciendo que falle sin haber modificado el código. Para evitarlo, habría que poder controlar la fecha y hora que utiliza el servicio durante las pruebas, en lugar de depender directamente de datetime.now().

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
