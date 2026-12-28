He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E232

## Entrada 1

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** Lee el PDF de la práctica y ayúdame a entender los requisitos de cada apartado. Explícame qué se pide, qué evidencias tengo que aportar y qué conceptos necesito tener claros antes de realizar cada ejercicio. No realices los ejercicios ni modifiques el repositorio.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica.
- **Dónde lo usé (parte, archivo o pregunta):** Consulta general del enunciado y de los requisitos del laboratorio.
- **Propósito (para qué lo necesitaba):** Entender mejor algunos apartados de la práctica y resolver dudas sobre lo que se esperaba en cada ejercicio.
- **Qué hace (con mis palabras; línea a línea si es corto):** Resume y explica los requisitos del enunciado, facilitando su comprensión antes de realizar los ejercicios.
- **Evidencia de ejecución:** No aplica.

## Entrada 2

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** Genera un checklist a partir de los requisitos del PDF de la práctica para que pueda comprobar si el trabajo que he realizado se ajusta a lo que se pide. Incluye los requisitos, las evidencias necesarias y los posibles puntos pendientes. No modifiques ningún archivo ni des por cumplido ningún requisito sin evidencia.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica.
- **Dónde lo usé (parte, archivo o pregunta):** Revisión de la bitácora, del PLAN-ACS.md y de los requisitos de las partes realizadas.
- **Propósito (para qué lo necesitaba):** Comprobar que no me había dejado ningún apartado o evidencia obligatoria.
- **Qué hace (con mis palabras; línea a línea si es corto):** Organiza los requisitos de la práctica en una lista de comprobación que puedo utilizar para revisar mi propio trabajo.
- **Evidencia de ejecución:** No aplica.

## Entrada 3

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** Formatea las tablas y los resultados que te proporciono utilizando Markdown. Mantén los datos, los valores numéricos y las conclusiones originales. Corrige únicamente el formato, la ortografía y los problemas de redacción, sin añadir resultados que no te haya proporcionado.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica.
- **Dónde lo usé (parte, archivo o pregunta):** Bitácora del laboratorio, especialmente las tablas de métricas de SonarQube, complejidad ciclomática, hotspots y bus factor.
- **Propósito (para qué lo necesitaba):** Mejorar la presentación y la legibilidad de los resultados obtenidos durante la práctica.
- **Qué hace (con mis palabras; línea a línea si es corto):** Organiza los datos en tablas Markdown y mejora la presentación del documento.
- **Evidencia de ejecución:** No aplica.

## Entrada 4 — Comprobación funcional de la API

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** Dame los request completos de cada prueba del 5.1
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Ejemplos de peticiones HTTP para probar la API.
- **Dónde lo usé (parte, archivo o pregunta):** Parte B. Comprobación del funcionamiento de la aplicación.
- **Propósito (para qué lo necesitaba):** Preparar las peticiones necesarias para comprobar las reglas de negocio.
- **Qué hace (con mis palabras; línea a línea si es corto):** Genera ejemplos de peticiones que permiten comprobar el comportamiento de la API utilizando datos ficticios.
- **Evidencia de ejecución:** E3 y resultados de las pruebas realizadas.

## Entrada 5

- **Herramienta:** Claude Code.
- **Prompt (resumen de las consultas):** Comprobar mediante GitHub CLI el estado del repositorio, los Pull Requests y la configuración aplicada. Que pasa con las PR de evidencias?
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Comandos de Git y GitHub CLI (gh).
- **Dónde lo usé (parte, archivo o pregunta):** Configuración y revisión del repositorio en GitHub.
- **Propósito (para qué lo necesitaba):** Verificar que la configuración del repositorio era correcta.
- **Qué hace (con mis palabras; línea a línea si es corto):** Permite consultar el estado de los Pull Requests, Issues, ramas, colaboradores, rulesets y Dependabot. También proporciona comandos para realizar operaciones sobre el repositorio.
- **Evidencia de ejecución:** Pull Requests #2, #4, #5, #6 y #7. Evidencias E2 y E2b.

## Entrada 6

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** haz tu automaticamente la prueba y dame la declaración de la AI que pondríamos en el doc
- **Código recibido (el fragmento, o la ruta del archivo donde está):** tests/caracterizacion/test_horario.py
- **Dónde lo usé (parte, archivo o pregunta):** Parte E, Paso E.3: las pruebas del horario, las dos tablas de la bitácora y el borrador de esta entrada.
- **Propósito (para qué lo necesitaba):** Comprobar los límites del horario sin probar todas las horas del día.
- **Qué hace (con mis palabras; línea a línea si es corto):** Realiza las pruebas de horario automáticamente. Con una hora válida, la API debe devolver un HTTP 201 (cita creada), siempre que se cumplan el resto de las condiciones. Con una hora fuera del horario de consulta, debe devolver un HTTP 422 con el mensaje «Fuera del horario de consulta». Se prueban las 07:45 y las 08:00 porque son valores límite. Las 07:45 deben rechazarse por estar fuera del horario, mientras que las 08:00 deben aceptarse por ser la primera hora válida. Así comprobamos que el límite inferior está correctamente implementado.
- **Evidencia de ejecución:** docs/evidencias/lab2/E6_20261226T192438Z.txt.

## Entrada 7

- **Herramienta:** Claude Code.
- **Prompt (propuesto, pendiente de ejecutar):** Ejecuta las pruebas de caracterización del apartado E mediante `pytest -m caracterizacion -v`. Comprueba los resultados, identifica las pruebas que fallan y explica el motivo de los errores, si los hubiera. No modifiques el código ni las pruebas existentes.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Comando de ejecución: `pytest -m caracterizacion -v`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte E. Ejecución y comprobación de las pruebas de caracterización.
- **Propósito (para qué lo necesitaba):** Verificar que las pruebas de caracterización se ejecutan correctamente antes de comenzar la refactorización.
- **Qué hace (con mis palabras; línea a línea si es corto):** Ejecuta únicamente las pruebas identificadas con el marcador `caracterizacion` y muestra individualmente el resultado de cada una.
- **Evidencia de ejecución:** docs/evidencias/lab2/E6_20261226T192438Z.txt.

## Entrada 8

- **Herramienta:** ChatGPT.
- **Prompt (literal, copiado tal cual):** Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.. Hacen falta 8 comentarios
- **Código recibido:** No aplica. Se recibieron ocho comentarios de revisión, sin código de implementación.
- **Dónde lo usé:** Parte F — Revisión estructural asistida por IA.
- **Propósito:** Comparar los resultados de una revisión asistida por IA con los de mi revisión manual e identificar posibles problemas que no había contemplado.
- **Qué hace:** Analiza el código de `servicio_citas.py` e identifica problemas de diseño, seguridad, concurrencia, testabilidad y mantenibilidad. Los comentarios se clasificaron posteriormente en seis correctos y dos discutibles.
- **Evidencia de ejecución:** `docs/revision-estructural.md`, donde se recoge la comparación y valoración de los comentarios recibidos.

## Entrada 9

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** en respuesta a su propuesta de corregir la consulta tras guardar la E7a.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `" WHERE telefono = :t ORDER BY inicio"` y `{"t": tel}`, en `src/citas_api/servicio_citas.py`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte E, paso E.5. La prueba de `test_seguridad.py` es la que proporciona la guía.
- **Propósito (para qué lo necesitaba):** Corregir la vulnerabilidad de inyección SQL del historial de pacientes.
- **Qué hace (con mis palabras; línea a línea si es corto):** La primera línea sustituye la concatenación directa del teléfono por el parámetro `:t`. La segunda asigna el valor de `tel` a dicho parámetro, evitando que el contenido introducido por el usuario se interprete como código SQL.
- **Evidencia de ejecución:** E7a (en rojo, antes de la corrección) y E7b (en verde, después de la corrección).

## Entrada 10

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «listo», después de cada commit, para que comprobara el paso antes de seguir con el siguiente.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Es una comprobación; el código de esta parte está en la entrada 11.
- **Dónde lo usé (parte, archivo o pregunta):** Parte G, pasos G.2 a G.6.
- **Propósito (para qué lo necesitaba):** Verificar que cada paso de la refactorización seguía la guía y no cambiaba el comportamiento.
- **Qué hace (con mis palabras; línea a línea si es corto):** Comprueba los cambios realizados y ejecuta las pruebas de caracterización después de cada paso. Que las 34 pruebas sigan pasando indica que se mantiene el comportamiento cubierto por ellas. Si alguna fallara, revisaría los últimos cambios y corregiría el problema antes de continuar con la refactorización.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E9_20261228T134618Z.txt`.

## Entrada 11

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «Listo». No hubo petición expresa: escribió el código al guiarme por los pasos G.3 y G.4.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `CancelarCita` y `ConsultarHistorial` en `src/citas_api/aplicacion/citas.py`; `crear_esquema`, `citas_activas_de`, `obtener`, `actualizar` y `_a_cita` en `src/citas_api/adaptadores/repositorio_sql.py`; `notificador_smtp.py` y `reloj_sistema.py` en la misma carpeta. El resto es de la guía.
- **Dónde lo usé (parte, archivo o pregunta):** Parte G, pasos G.3 y G.4.
- **Propósito (para qué lo necesitaba):** Completar las piezas que la guía deja por escribir en la refactorización.
- **Qué hace (con mis palabras; línea a línea si es corto):**
  - `CancelarCita`: busca la cita, comprueba que existe y que cumple las condiciones de cancelación, actualiza su estado y envía la notificación al paciente.
  - `ConsultarHistorial`: elimina los espacios del número de teléfono y consulta las citas del paciente a través del repositorio.
  - `repositorio_sql.py`: implementa las operaciones de lectura y escritura en PostgreSQL utilizando consultas parametrizadas.
  - `notificador_smtp.py`: se encarga del envío de notificaciones. Utiliza `with` para gestionar la conexión SMTP y cerrarla incluso si se produce un error durante el envío.
  - `reloj_sistema.py`: proporciona la fecha y hora actual mediante una implementación del puerto `Reloj`, evitando que los casos de uso dependan directamente del reloj del sistema.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E9_20261228T134618Z.txt`.

## Entrada 12

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «listo». No hubo petición expresa: escribió las pruebas al guiarme por el paso G.7.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `tests/unit/test_api.py` y `tests/unit/test_casos_de_uso.py`, salvo las dos primeras pruebas de este último, que son de la guía, igual que `tests/unit/dobles.py`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte G, paso G.7. También para revisar mi cálculo del paso G.8 y medir la cobertura.
- **Propósito (para qué lo necesitaba):** Probar las reglas de negocio sin Docker, incluida la de las 24 horas, y comprobar que se cumple el RC-3.
- **Qué hace (con mis palabras; línea a línea si es corto):** Las pruebas unitarias comprueban las reglas de reserva, cancelación y consulta del historial utilizando dobles de prueba en lugar de PostgreSQL, SMTP y el reloj del sistema. También comprueban los valores límite de la regla de las 24 horas y que la API devuelve los códigos HTTP correspondientes a cada error. La medición de los tiempos de ejecución y de la cobertura permite comprobar que se cumple el RC-3, con 24 pruebas superadas en 0,37 segundos sin Docker y una cobertura del 100 % en dominio y aplicación.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E10a_20261228T135930Z.txt` y `docs/evidencias/lab2/E10b_20261228T140020Z.txt`.

## Entrada 13

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «Listo». No hubo petición expresa: me guio por los pasos H.1 a H.3.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Los contratos de `pyproject.toml` son los de la guía.
- **Dónde lo usé (parte, archivo o pregunta):** Parte H: `pyproject.toml`, bitácora (H.2) y ADR-0002.
- **Propósito (para qué lo necesitaba):** Añadir la configuración de la guía, comprobar las evidencias, hacerme preguntas para la ADR y dar formato a mis respuestas.
- **Qué hace (con mis palabras; línea a línea si es corto):** La configuración de import-linter permite comprobar automáticamente tres contratos de arquitectura:
  - El primer contrato comprueba que las dependencias entre las capas respetan el orden establecido: API, adaptadores, aplicación y dominio.
  - El segundo comprueba que el dominio no depende de frameworks ni de tecnologías de infraestructura como FastAPI, SQLAlchemy o SMTP.
  - El tercero comprueba que los casos de uso no dependen directamente ni indirectamente de las tecnologías prohibidas.

  La prueba de fuego permite verificar que import-linter detecta tanto las dependencias directas como las indirectas. Una vez eliminados los imports introducidos intencionadamente, los tres contratos vuelven a cumplirse.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E11a_20261228T141745Z.txt` y `docs/evidencias/lab2/E11b_20261228T141816Z.txt`.

## Entrada 14
- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «listo». No hubo petición expresa: me guio por los pasos I.1 a I.5.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Escrito por Claude Code: `language_version` en `.pre-commit-config.yaml`; el paso «Cobertura de las pruebas unitarias (RC-3 del plan)» en `.github/workflows/calidad.yml`; la regla C901 y `max-complexity` en `pyproject.toml`. El resto es de la guía.
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, pasos I.1 a I.5, ADR-0003 y bitácora (I.4).
- **Propósito (para qué lo necesitaba):** Poner en marcha los gates, cumplir en G1 lo que prometen RC-3 y RC-5, y dar formato a mis respuestas.
- **Qué hace (con mis palabras; línea a línea si es corto):**
  - `language_version`: establece la versión de Go que deben utilizar los hooks de pre-commit y solo afecta a gitleaks.
  - El paso de cobertura en `calidad.yml` comprueba que las pruebas unitarias alcanzan al menos el 80 % de cobertura en dominio y aplicación, tal como establece el RC-3.
  - La regla C901 de Ruff y `max-complexity` permiten detectar funciones cuya complejidad ciclomática supera el límite de 10 establecido en el RC-5.
  - También me ayudó a analizar el resultado de Trivy, comprobar que la dependencia `python-multipart` no se utilizaba y documentar en la ADR-0003 mi decisión de eliminarla. Revisamos además cómo Trivy y Dependabot se complementan en la detección de vulnerabilidades.
- **Evidencia de ejecución:** `docs/evidencias/lab2/E13a_20261228T144824Z.txt` y `docs/evidencias/lab2/E13b_20261228T145548Z.txt`.

## Entrada 15

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** Le pegué la salida de SonarQube con el aviso `secrets:S6698` en `src/citas_api/api/app.py`, línea 66.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `create_engine(os.environ["DATABASE_URL"])` en `src/citas_api/api/app.py`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, después del paso I.5: G2 fallaba en `main`.
- **Propósito (para qué lo necesitaba):** Corregir la vulnerabilidad que detectó SonarQube.
- **Qué hace (con mis palabras; línea a línea si es corto):** Obtiene la cadena de conexión a PostgreSQL directamente de la variable de entorno `DATABASE_URL`, eliminando las credenciales que estaban escritas en el código como valor por defecto. Si la variable de entorno no está definida, la aplicación devuelve un error en lugar de utilizar unas credenciales preestablecidas. De esta forma, las credenciales se gestionan fuera del código y se corrige el problema detectado por SonarQube.
- **Evidencia de ejecución:** Checks del PR #25.

## Entrada 16

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «listo». No hubo petición expresa: me guio por el paso I.6.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Las órdenes `sed` que introducen los dos fallos: el import prohibido con `# noqa: F401` en `dominio/modelos.py` y el f-string en `adaptadores/repositorio_sql.py`. Ninguno se fusionó. El token falso y las órdenes de evidencia son de la guía.
- **Dónde lo usé (parte, archivo o pregunta):** Parte I, paso I.6.
- **Propósito (para qué lo necesitaba):** Provocar los fallos a propósito y comprobar que cada gate los bloquea.
- **Qué hace (con mis palabras; línea a línea si es corto):**
  - Introduce un import prohibido en el dominio para comprobar que import-linter detecta el incumplimiento de los contratos de arquitectura. El comentario `# noqa: F401` evita que Ruff lo detecte antes por tratarse de un import sin utilizar.
  - Introduce una consulta SQL construida mediante un f-string para comprobar que la regla de Semgrep detecta este patrón de código inseguro y bloquea el pipeline.
  - El token falso permite comprobar que Gitleaks impide incorporar secretos al repositorio.
  - Las pruebas permiten comprobar que los controles de calidad no solo funcionan cuando el código es correcto, sino que también bloquean los cambios cuando se incumplen las reglas establecidas. Ninguno de los fallos introducidos intencionadamente se incorporó a `main`.
- **Evidencia de ejecución:** E12a, E12b, E14a, E14b y E14c, en `docs/evidencias/lab2/`.

## Entrada 17

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** Le pegué la salida de SonarQube con las ocho métricas de la versión 1.0.0 y, después, mis conclusiones.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Son datos en las tablas de las secciones 7 y 12 de `docs/quality/PLAN-ACS.md` y la versión en `pyproject.toml`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte J, paso J.1.
- **Propósito (para qué lo necesitaba):** Reunir las mediciones, rellenar las tablas y dar formato a mis conclusiones.
- **Qué hace (con mis palabras; línea a línea si es corto):** Recopila los resultados de SonarQube Cloud, Ruff y pytest para comparar las métricas de calidad de las versiones 0.9 y 1.0.0 y comprobar el cumplimiento de los requisitos del PLAN-ACS. También me ayudó a identificar qué métricas no se pueden comparar directamente, como las líneas de código y la deuda técnica, debido al cambio en el alcance del análisis de SonarQube. Por último, dio formato a las tablas y a mis conclusiones y actualizó la versión de la aplicación a 1.0.0 en `pyproject.toml`.
- **Evidencia de ejecución:** Salida de SonarQube Cloud, Ruff y pytest sobre el commit `d7bda1c`.## Entrada 18

## Entrada 18

- **Herramienta:** Claude Code.
- **Prompt (literal, copiado tal cual):** «listo». No hubo petición expresa: me guio por el paso J.2.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** No aplica. Las órdenes de la Release y del paquete son de la guía.
- **Dónde lo usé (parte, archivo o pregunta):** Parte J, paso J.2, y los enlaces de `docs/evidencias/lab2/INDICE.md`.
- **Propósito (para qué lo necesitaba):** Publicar la Release y comprobar que el paquete adjunto es correcto.
- **Qué hace (con mis palabras; línea a línea si es corto):** Ejecutó las pruebas de verificación para que todo estuviera ok
- **Evidencia de ejecución:** `docs/evidencias/lab2/E15_20261228T160511Z.txt`.
