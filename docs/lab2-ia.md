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