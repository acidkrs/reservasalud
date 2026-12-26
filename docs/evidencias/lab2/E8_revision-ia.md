Herramienta: ChatGPT · Fecha: 2026-12-26 · En un chat · Archivo: servicio_citas.py (versión lab2-inicio)
# Revisión de código Python — servicio_citas.py

## Comentario 1

- **Ubicación:** `ServicioCitas.__init__()`.
- **Principio o regla:** DIP (SOLID).
- **Gravedad:** Alta.
- **Motivo:** La clase instancia directamente el motor de base de datos y configura el servicio SMTP, generando una dependencia directa de tecnologías concretas.
- **Propuesta:** Recibir las dependencias mediante el constructor y utilizar interfaces que permitan sustituir sus implementaciones.

## Comentario 2

- **Ubicación:** `ServicioCitas.reservar()`.
- **Principio o regla:** SRP (SOLID).
- **Gravedad:** Media.
- **Motivo:** El método realiza validaciones, consultas a la base de datos, asignación de profesionales y envío de notificaciones.
- **Propuesta:** Separar estas responsabilidades en funciones o componentes independientes.

## Comentario 3

- **Ubicación:** `DURACIONES` y `ServicioCitas.reservar()`.
- **Principio o regla:** DRY.
- **Gravedad:** Media.
- **Motivo:** La duración de las citas está definida tanto en una constante como en una estructura condicional, lo que puede provocar inconsistencias.
- **Propuesta:** Utilizar el diccionario `DURACIONES` como única fuente para calcular la duración de las citas.

## Comentario 4

- **Ubicación:** `ServicioCitas.__init__()`, configuración de `DATABASE_URL`.
- **Principio o regla:** Seguridad, CWE-798.
- **Gravedad:** Media.
- **Motivo:** La cadena de conexión por defecto contiene credenciales explícitas. Si se utiliza esta configuración fuera del entorno local, podría introducir un riesgo de seguridad.
- **Propuesta:** Eliminar las credenciales del código y exigir una configuración externa de la conexión.

## Comentario 5

- **Ubicación:** `ServicioCitas.reservar()`, selección del profesional.
- **Principio o regla:** Integridad de datos y concurrencia.
- **Gravedad:** Alta.
- **Motivo:** La comprobación de disponibilidad no contempla el solapamiento entre citas ni garantiza que dos solicitudes concurrentes no asignen el mismo hueco.
- **Propuesta:** Validar los intervalos completos de las citas y establecer restricciones o mecanismos de control de concurrencia en la base de datos.

## Comentario 6

- **Ubicación:** `ServicioCitas.reservar()` y `ServicioCitas.cancelar()`.
- **Principio o regla:** Testabilidad.
- **Gravedad:** Media.
- **Motivo:** Las validaciones temporales dependen directamente del reloj del sistema, dificultando la reproducción de determinados escenarios durante las pruebas.
- **Propuesta:** Introducir una dependencia que proporcione la fecha y hora actual y que pueda sustituirse durante las pruebas.

## Comentario 7

- **Ubicación:** `ServicioCitas.reservar()` y `ServicioCitas.cancelar()`, envío de notificaciones.
- **Principio o regla:** Gestión de errores y recursos.
- **Gravedad:** Media.
- **Motivo:** Si el envío del mensaje falla, la conexión SMTP podría quedar abierta. Además, los cambios en la base de datos ya se habrán confirmado.
- **Propuesta:** Utilizar un gestor de contexto para la conexión SMTP y establecer un mecanismo de gestión de errores y reintentos para las notificaciones.

## Comentario 8

- **Ubicación:** Firmas de los métodos `reservar()`, `cancelar()` e `historial()`.
- **Principio o regla:** Estilo y mantenibilidad (PEP 484).
- **Gravedad:** Baja.
- **Motivo:** Los métodos no incluyen anotaciones de tipos, lo que dificulta conocer los parámetros esperados y los valores devueltos.
- **Propuesta:** Incorporar anotaciones de tipos en los parámetros y valores de retorno, utilizando modelos de datos cuando corresponda.