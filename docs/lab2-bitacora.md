# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

Identificador de clase: Como todavía no dispongo del código E0NN asignado por el profesor, he utilizado provisionalmente E232 para ejecutar el script `scripts/verificar_lab2.sh` y generar las evidencias. Cuando tenga el código correcto, lo cambiaré y volveré a generar las evidencias.

Entorno de trabajo: Estoy utilizando Ubuntu 22.04 con Python 3.12.12 en un entorno virtual gestionado con uv, ya que la versión de Python que viene por defecto con esta distribución es la 3.10.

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

El Makefile utiliza `docker compose`, con espacio, que corresponde a Docker Compose v2. En mi caso tengo instalada la versión v2.21.0. La versión 1.29.2 utiliza `docker-compose`, con guion.

Con la versión 1.29.2, `make arrancar` fallaría porque el Makefile está preparado para trabajar con Docker Compose v2.

El comando `docker ps` no devuelve ningún contenedor con ese nombre. En mi caso estoy trabajando desde Ubuntu 22.04 sobre WSL2, con Docker 28.4.0 y Docker Compose v2.21.0.

### A.7 Política de uso de IA

Lo que dice la guía (sección 4.5):

- Código copiado de una IA con las cuatro condiciones: «Si cumple las cuatro, puntúa con normalidad».
- Commits hechos por un agente: «Si una IA hace vuestros commits, perdéis el 35 % de la nota o 3 puntos, lo que sea mayor».

Creo que la diferencia está en lo que se quiere evaluar en la práctica. Puedes utilizar la IA para generar una función y aun así entender perfectamente lo que hace. En cambio, si dejas que un agente haga los commits, es más difícil saber si has sido tú quien ha decidido cómo organizar el trabajo, qué cambios hacer y cuándo hacerlos.

### B.2 Reserva de prueba y SMS

Evidencia E3: [E3_20261226T164234Z.txt](evidencias/lab2/E3_20261226T164234Z.txt) (reserva, historial y SMS en Mailpit). He utilizado los puertos 18000 para la API y 18025 para Mailpit, ya que son los que aparecen en `compose.yaml`, en lugar del 8000 y 8025 que indica la guía.

### B.3 Reglas de negocio

**reservar**

- Línea 69: Solo se admiten tres especialidades: cardiología (cardiologia), dermatología (dermatologia) y medicina general (medicina_general). → 422, «Especialidad desconocida»
- Línea 71: Tanto el nombre del paciente (paciente) como el teléfono (telefono) son obligatorios. Si falta alguno o está vacío, no se realiza la reserva. → 422, «Faltan datos del paciente»
- Línea 74: El teléfono debe contener al menos 9 cifras, sin contar los espacios ni el prefijo +. → 422, «Teléfono no válido»
- Línea 76: La fecha "29/12/2026" no es válida porque `datetime.fromisoformat()` espera el formato ISO 8601. Por ejemplo, "2026-12-29T10:00:00". → 422, «Fecha no válida»
- Línea 80: Se compara la fecha de la cita con `datetime.now()` para evitar que se puedan reservar citas en el pasado. → 422, «No se puede reservar en el pasado»
- Línea 82: No se pueden reservar citas los sábados ni los domingos. → 422, «La consulta no abre en fin de semana»
- Línea 84: Las citas deben empezar en los minutos 00, 15, 30 o 45, y los segundos tienen que ser 0. → 422, «Las citas empiezan cada 15 minutos»
- Línea 86: El horario permitido es de 08:00 a 19:30. Ambas horas están incluidas. → 422, «Fuera del horario de consulta»
- Líneas 99 a 111: Si todos los profesionales de la especialidad tienen una cita activa a la misma hora de inicio, o no hay profesionales de esa especialidad, no se puede realizar la reserva. → 409, «No hay profesionales libres»
  - Si la Dra. Ferrer tiene una cita de 10:00 a 10:45, el código permite asignarle otra a las 10:15. El problema es que solo compara la hora de inicio de las citas y no tiene en cuenta cuánto duran.

**cancelar**

- Línea 149: Si no existe una cita con ese identificador, devuelve un 404. → 404, «La cita no existe»
- Línea 151: Solo se pueden cancelar citas que tengan el estado activa. → 409, «La cita ya estaba cancelada»
- Línea 153: No se puede cancelar una cita cuya fecha y hora ya hayan pasado. → 409, «La cita ya ha pasado»
- Línea 155: Se necesitan al menos 24 horas de antelación para cancelar una cita. Si faltan exactamente 24 horas en el momento de la comparación, se permite la cancelación porque se utiliza < y no <=. → 409, «Solo se puede cancelar con 24 horas de antelación»

### B.4 Mapa de componentes

Hay tres flechas rojas que salen de ServicioCitas: una hacia PostgreSQL, otra hacia el servidor SMTP (Mailpit) y otra hacia el reloj del sistema.

Para comprobar si una fecha cae en fin de semana no necesito consultar la base de datos. Sin embargo, al crear una instancia de ServicioCitas, el constructor intenta conectarse a PostgreSQL y crear las tablas. Si la base de datos no está disponible, ni siquiera puedo probar esa regla. Aquí se ve el acoplamiento que existe entre la lógica de negocio y la infraestructura.

También hay un problema con las fechas. Una prueba que funciona hoy podría fallar dentro de unos días simplemente porque la fecha de la cita ya ha pasado. Para evitarlo, habría que poder fijar la fecha y hora durante las pruebas en lugar de utilizar directamente `datetime.now()`.

### C.1 Línea base de SonarQube Cloud

Evidencia E4: [E4_20261226T172411Z.txt](evidencias/lab2/E4_20261226T172411Z.txt). Proyecto `acidkrs_reservasalud`, rama `main`, commit `7569a0e`.

| Medida | Valor | Qué me dice |
|---|---|---|
| Lines of Code | 622 | Solo 216 líneas son código de la aplicación. El resto son pruebas, scripts y configuración. |
| Maintainability rating y número de issues | A, 0 issues | Me llama la atención que tenga una A cuando, según el enunciado, nadie se atreve a tocar el código. |
| Technical Debt | 36 min | Los 36 minutos corresponden a los avisos de los scripts Bash, no a la aplicación. |
| Technical Debt Ratio | 0,2 % | Es un valor muy bajo, teniendo en cuenta que la A llega hasta el 5 %. |
| Security issues y Security Hotspots | 9 issues (E), 0 hotspots | Lo más preocupante es la vulnerabilidad de severidad alta (detalle en privado, paso C.5) y las contraseñas de PostgreSQL que aparecen en el código. |
| Duplications | 0,0 % | Es un buen dato, pero que no haya código duplicado no significa que sea fácil de mantener. |

### C.2 Ruff y complejidad ciclomática

Cálculo de `cancelar`: P = 4 (cuatro `if`), V(G) = P + 1 = 5.

La complejidad ciclomática es 5, por lo que necesitaría al menos cinco pruebas para comprobar estos casos:

- La cita no existe.
- La cita ya está cancelada.
- La fecha de la cita ya ha pasado.
- Faltan menos de 24 horas para la cita.
- La cita se cancela correctamente.

Dos de los cuatro `if` utilizan `datetime.now()`: el que comprueba si la cita ya ha pasado y el que comprueba si faltan menos de 24 horas.

En ambos casos, el resultado de la prueba depende del momento en el que se ejecute. Lo ideal sería poder fijar la fecha y hora para comprobar las dos condiciones sin depender del reloj del sistema.

Resultado de Ruff (`ruff check src` da un único problema, `B904` en la línea 79):

| Función | V(G) según Ruff |
|---|---|
| `crear_tablas` | 3 |
| `reservar` | 13 |
| `cancelar` | 5 |
| `historial` | 2 |

Pondría un máximo de 10 porque la función reservar me ha costado más entenderla que cancelar y creo que exigir más de diez pruebas para una sola función es excesivo.

### C.3 Hotspots y bus factor

| Archivo | Cambios (commits) | Suma de V(G) | Cambios × V(G) |
|---|---|---|---|
| `src/citas_api/servicio_citas.py` | 10 | 24 | 240 |
| `src/citas_api/main.py` | 3 | 5 | 15 |

- Hotspot: `servicio_citas.py`. El resultado es 16 veces superior al de `main.py` (240 frente a 15), por lo que empezaría revisando este archivo.
- Bus factor: Marta Ruiz hizo 8 de los 10 commits de `servicio_citas.py`, un 80 %. Si Marta se fuera, el problema sería que el resto del equipo tendría que mantener un código que apenas ha tocado y que probablemente no conoce tan bien como ella.
- Conventional Commits: Solo 4 de los 15 mensajes siguen este formato (26,7 %):
  - `chore: punto de partida del Lab 2`
  - `feat(dominio): módulo agenda para la refactorización`
  - `docs: README`
  - `fix: cardiología dura 45 minutos`

### C.4 Ratio de deuda técnica

Ratio = 36 / (30 × 622) × 100 = 0,193 % ≈ 0,2 %. Coincide con el valor de `sqale_debt_ratio` de la E4.

Calificación: A, al estar por debajo del 5 %.

No creo que la A refleje la situación real del código. Por un lado, tenemos una función como `reservar` con una complejidad de 13. Por otro, el indicador de `servicio_citas.py` es 16 veces mayor que el de `main.py` y el 80 % de sus cambios los ha hecho una sola persona. Con estos datos entiendo que el equipo no se sienta cómodo modificando el código, aunque SonarQube le dé una A.

### C.5 Vulnerabilidad y aviso privado

He documentado la vulnerabilidad en un aviso de seguridad privado de GitHub (borrador). Los detalles los he añadido una vez corregida, en la Parte E.

- Severidad alta (High): Le he asignado esta severidad porque permite consultar información médica de otros pacientes sin necesidad de autenticarse.
- Plazo de resolución: Tengo 7 días para corregirla, según el plan de ReservaSalud.
- Detección en SonarQube: Ya aparecía entre los problemas de seguridad del apartado C.1, clasificada como Blocker.

Detalle de la prueba contra mi API local, con las dos peticiones del Paso C.5 (corrección en las evidencias E7a y E7b):

La primera petición devuelve una sola cita (ID 2), correspondiente al paciente cuyo teléfono se ha indicado. La segunda devuelve las tres citas (ID 1, 2 y 3), aunque pertenecen a pacientes distintos.

Si fueran pacientes reales, cualquier persona podría consultar las citas de otros pacientes sin conocer sus números de teléfono, accediendo a información confidencial como la especialidad médica, el médico asignado, la fecha y el estado de las citas. Esto supondría una vulneración de la privacidad de los pacientes y podría tener consecuencias legales relacionadas con el RGPD.

## Sesión 2 (Partes D a F)

### E.3 Horario: clases de equivalencia y valores límite

Valores probados en `tests/caracterizacion/test_horario.py`:

| Clase de equivalencia de la hora de inicio | ¿Válida o no válida? | Representante elegido |
|---|---|---|
| Antes de la apertura | No válida | 06:00 |
| Dentro del horario, en múltiplos de 15 minutos | Válida | 12:30 |
| Después del último inicio permitido | No válida | 21:00 |
| Minuto que no es múltiplo de 15 | No válida | 10:07 |
| Sábado o domingo | No válida | Sábado y domingo a las 10:00 |

| Límite | Valor justo debajo | Valor en el límite | Valor justo encima |
|---|---|---|---|
| Apertura (08:00), con paso de 15 min | 07:45 (no válida) | 08:00 (válida) | 08:15 (válida) |
| Último inicio (19:30), con paso de 15 min | 19:15 (válida) | 19:30 (válida) | 19:45 (no válida) |

### E.4 La regla de las 24 horas

Si ejecuto la prueba un viernes, la API rechazará la reserva para el sábado porque no admite citas en fin de semana. Si la ejecuto un martes a las 20:00 y utilizo esa misma hora para el miércoles, también rechazará la reserva por estar fuera del horario de consulta. En ambos casos, no llegaría a probar la regla de cancelación.

## Sesión 3 (Partes G y H)

### G.2 Puertos

Las tres dependencias externas que identifiqué en el B.4 se corresponden con los siguientes puertos:

- PostgreSQL → `RepositorioCitas`.
- SMTP → `Notificador`.
- Reloj del sistema → `Reloj`.

Al utilizar el puerto `Reloj` en lugar de llamar directamente a `datetime.now()`, puedo fijar la fecha y hora durante las pruebas. Esto me permite comprobar la regla de cancelación de las 24 horas sin depender del momento en el que se ejecute la prueba y obtener siempre el mismo resultado.

### G.8 Tiempo y determinismo de las suites

Valores medidos (E10a): `tc` = 48,8 ms por prueba de caracterización y `tu` = 1,9 ms por prueba unitaria.

1. Todas de caracterización: 400 × 48,8 ms = 19.520 ms = 19,52 s.
2. Con el 90 % unitarias: 0,9 × 400 × 1,9 ms + 0,1 × 400 × 48,8 ms = 684 + 1.952 = 2.636 ms = 2,636 s.
3. Cociente (resultado 1 / resultado 2): 19.520 / 2.636 = 7,41.
4. Comprobación: 48,8 / 1,9 = 25,68. El resultado es correcto, ya que 7,41 está entre 1 y 25,68.
5. ¿Cumple mi suite unitaria el RC-3 del plan? Sí, en cuanto al tiempo de ejecución y la independencia de la infraestructura, porque las 24 pruebas pasan en 0,37 segundos con Docker parado (E10b). La cobertura de `dominio` y `aplicacion` es del 100 %, por encima del 80 % exigido.
6. ¿Es determinista ahora la prueba de las 24 horas? Sí, porque podemos fijar la fecha y hora mediante el puerto `Reloj`, consiguiendo que la prueba obtenga siempre el mismo resultado independientemente del momento en el que se ejecute.

### H.2 Prueba de fuego de los contratos

**¿Por qué falla también el contrato de los casos de uso?** Porque `aplicacion.citas` importa `dominio.modelos`, que a su vez importa `smtplib` y `sqlalchemy`. Aunque no haya modificado la capa de aplicación, esta pasa a depender indirectamente de tecnologías que tiene prohibidas.

**¿Qué me dice eso sobre las dependencias indirectas (transitivas)?** Que no basta con comprobar los imports directos de cada capa. Una dependencia introducida en el dominio puede afectar a otras capas que dependen de él. Import-linter permite detectar también estas dependencias indirectas y evitar que se incumplan los contratos de arquitectura.

## Sesión 4 (Partes I y J)

### I.4 Trivy y Dependabot

La ventaja de Trivy es que permite detectar vulnerabilidades y bloquear un PR antes de incorporar cambios a la rama principal. Dependabot, en cambio, monitoriza las dependencias del repositorio aunque no se realicen cambios en el código.

Si mañana se publica una nueva CVE de una dependencia que hoy no presenta vulnerabilidades, Dependabot me avisaría cuando la vulnerabilidad se incorporase a su base de datos de avisos, mientras que Trivy la detectaría en la siguiente ejecución del pipeline, siempre que su base de datos estuviera actualizada. Por eso considero que ambas herramientas son complementarias.

Prueba de fuego de G3: este PR se cierra sin fusionar.
