# Revisión estructural de `servicio_citas.py` · Lab 2 · E232

## 1. Mi revisión

Líneas según la versión heredada (etiqueta `lab2-inicio`).

| Smell o principio | Dónde (línea) | Severidad | Comentario con Conventional Comments |
|---|---|---|---|
| DIP | `ServicioCitas`, 35, 131 y 172 | Alta | **issue (blocking):** El servicio crea directamente las conexiones a PostgreSQL y SMTP, lo que dificulta sustituirlas por implementaciones simuladas durante las pruebas. Inyectaría las dependencias a través del constructor del servicio utilizando interfaces, de forma que podamos sustituir los adaptadores de PostgreSQL y SMTP por implementaciones simuladas durante las pruebas. |
| DRY | `DURACIONES`, 15, y `reservar`, 88 a 91 | Media | **suggestion (non-blocking):** Las duraciones están definidas en `DURACIONES`, pero también dentro de `reservar`. Si se modifica una duración en un sitio y no en el otro, el comportamiento será inconsistente. Mantendría las duraciones únicamente en `DURACIONES` y haría que `reservar` consultase ese diccionario para calcular la hora de finalización de la cita. |
| Mezcla de capas | `reservar`, 69 a 87 y 111 | Alta | **issue (blocking):** Las reglas de negocio lanzan directamente excepciones HTTP de FastAPI, cuando no deberían depender de la tecnología utilizada para exponer la API. Sustituiría las excepciones HTTP por excepciones propias del dominio y dejaría que la capa de presentación se encargase de convertirlas en respuestas HTTP 422 o 409, según corresponda. |

Considero que la primera y la tercera deben bloquear un PR de refactorización arquitectónica porque contradicen el objetivo de separar la lógica de negocio de la infraestructura.

## 2. Auditoría de la revisión de la IA

Revisión completa y sin retocar: [E8_revision-ia.md](evidencias/lab2/E8_revision-ia.md). La IA no dio números de línea; los de esta tabla son de la versión `lab2-inicio`.

| Comentario de la IA (resumido) | Clasificación | Prueba que lo demuestra |
|---|---|---|
| 1. El servicio crea sus dependencias (DIP) | Correcto | `create_engine` en la línea 35 y `smtplib.SMTP` en la 131 y la 172 |
| 2. `reservar` tiene demasiadas responsabilidades (SRP) | Correcto | Líneas 67 a 141 y V(G) = 13 en la [E5](evidencias/lab2/E5_20261226T173821Z.txt) |
| 3. La duración está definida dos veces (DRY) | Correcto | Líneas 15 y 88 a 91 |
| 4. Credenciales en el código (CWE-798) | Discutible | Líneas 31 a 34. Las credenciales existen, pero son valores por defecto para el entorno local y pueden sustituirse mediante una variable de entorno. |
| 5. Citas solapadas y reservas simultáneas | Correcto | `test_citas_solapadas_se_asignan_al_mismo_profesional` (Issue #10). Con dos reservas a la vez, 19 de 20 intentos asignaron la misma hora al mismo profesional |
| 6. Depende del reloj del sistema | Correcto | `datetime.now()` en las líneas 80, 153 y 155, y apartado E.4 de la [bitácora](lab2-bitacora.md) |
| 7. Si falla el SMS, la conexión puede quedar abierta y la cita ya está guardada | Correcto | Con un servidor SMTP que rechaza el mensaje, la cita queda guardada y no se llega a `s.quit()`: la conexión sigue abierta hasta que Python descarta la excepción |
| 8. Faltan anotaciones de tipos (PEP 484) | Discutible | Las anotaciones de tipos mejoran la mantenibilidad, pero [PEP 484](https://peps.python.org/pep-0484/) no establece que sean obligatorias. |

Resultado: 6 correctos, 2 discutibles y 0 alucinaciones.

## 3. Comparación de las dos revisiones

- **Qué encontré yo que la IA no vio:** Detecté que las reglas de negocio utilizan excepciones HTTP de FastAPI, algo que la IA no mencionó. Esto supone un acoplamiento innecesario entre el dominio y la capa de presentación.
- **Qué vio la IA que yo no:** La IA detectó problemas de concurrencia en las reservas y de gestión de errores y conexiones SMTP. Aunque ya conocía el problema de las citas solapadas, no lo había incluido en mi revisión.
- **¿Detectó la inyección SQL?** No detectó la inyección SQL. Esto demuestra que una revisión con IA puede ser útil como complemento, pero no debería sustituir una revisión manual ni las herramientas de análisis de seguridad.
- **Cuánto habría costado comprobarlo todo:** Estimo que habría tardado entre una y dos horas en comprobar todas sus afirmaciones sin las pruebas de caracterización. La comprobación de las reservas concurrentes habría sido la más costosa por la necesidad de reproducir y verificar el problema en varias ejecuciones.
