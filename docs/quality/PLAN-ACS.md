# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-26 | E232 | Primera versión: secciones 1, 2, 3, 5, 6 (inicio), 7, 8, 12 (línea base), 13 y 14 |
| 0.1 | 2026-12-28 | E232 | Cierre del Lab 2: G0 a G3 implantados (§7) y columna v1.0.0 (§12) |

## 1. Propósito, alcance y contexto  ·  Lab 2
<!-- Producto, usuarios, características críticas ISO/IEC 25010 y requisitos de calidad medibles. -->

### Producto y alcance

citas-api es la API de gestión de citas de una plataforma SaaS para clínicas privadas, desarrollada en Python con FastAPI y PostgreSQL. Permite reservar y cancelar citas, consultar el historial de los pacientes y enviar avisos por SMS.

Los principales usuarios son los pacientes que reservan sus citas y el personal administrativo de las clínicas que gestiona las reservas. También hay que tener en cuenta al equipo de desarrollo, que se encarga de mantener el código y corregir los problemas que vayan apareciendo.

El plan se limita a la API de citas y a su evolución desde la versión 0.9. Quedan fuera la web de las clínicas y la pasarela de SMS, aunque sí se tendrá en cuenta cómo se integra la API con esta última.

### Línea base (versión 0.9)

Medida en la Parte C sobre el commit `7569a0e`; el detalle está en la [bitácora](../lab2-bitacora.md).

| Medida | Valor | Evidencia |
|---|---|---|
| Líneas de código | 622 | E4 |
| Mantenibilidad | A | E4 |
| Deuda técnica | 36 min | E4 |
| Ratio de deuda técnica | 0,2 % | E4 |
| Avisos de seguridad | 9 (calificación E) | E4 |
| Duplicación | 0,0 % | E4 |
| V(G) máxima (`reservar`) | 13 | E5 |
| Puntuación de hotspot de `servicio_citas.py` | 240 | E5 |
| Cambios de `servicio_citas.py` hechos por una sola persona | 80 % | E5 |

### Requisitos de calidad

| ID | Característica · subcaracterística | Requisito medible | Cómo se mide (evidencia) |
|---|---|---|---|
| RC-1 | Seguridad · Confidencialidad | 0 vulnerabilidades altas o críticas abiertas más allá del plazo de §8 | Semgrep y Trivy en G1, SonarQube Cloud en G2 |
| RC-2 | Mantenibilidad · Modularidad | 0 contratos de arquitectura rotos en main | import-linter en G0 y G1 |
| RC-3 | Mantenibilidad · Capacidad para ser probado | Las pruebas unitarias deben poder ejecutarse sin Docker, PostgreSQL ni SMTP, en menos de 5 segundos y con una cobertura mínima del 80 % en las carpetas dominio y aplicacion. | pytest y pytest-cov en G1 |
| RC-4 | Eficiencia de desempeño · Comportamiento temporal | El 95 % de las peticiones de reserva deben responder en menos de 500 ms bajo una carga de 50 usuarios simultáneos (pendiente de medir en el Lab 5). | Prueba de carga, Lab 5 |
| RC-5 | Mantenibilidad · Capacidad para ser modificado | Ninguna función debe superar una complejidad ciclomática de 10 en la versión 1.0.0. | Ruff, regla C901, en G0 y G1 |

### Justificación de los umbrales

- **RC-3:** Partimos de no tener ninguna prueba unitaria y me parece un objetivo razonable para esta primera versión, además de coincidir con el umbral que exige SonarQube para el código nuevo.
- **RC-4:** He elegido 50 usuarios simultáneos pensando en una clínica en la que coincidan varios pacientes reservando cita y personal administrativo utilizando la aplicación. Los 500 ms me parecen un tiempo de respuesta razonable para una operación de este tipo. Son valores de partida que habrá que comprobar en el Lab 5, ya que todavía no tenemos datos reales de carga ni de rendimiento. La prueba se realizará en un runner de GitHub Actions (`ubuntu-24.04`) con 4 CPU y 16 GB de RAM durante 5 minutos, utilizando Docker Compose y simulando 50 usuarios concurrentes.
- **RC-5:** Exigiría que ninguna función supere una complejidad de 10 en la versión 1.0.0, ya que vamos a refactorizar reservar y no tiene mucho sentido dejarla como excepción.

## 2. Marco normativo  ·  Lab 2
<!-- RGPD (datos de salud), CRA o NIS2 (y por qué), ENS si aplica, AI Act para la IA de huecos. -->

- **RGPD en las pruebas y los logs:** Para las pruebas utilizaría datos ficticios, nunca datos de pacientes reales. En los logs evitaría registrar nombres, teléfonos, información médica, contraseñas y otros datos que permitan identificar a un paciente.
- **RGPD y los prompts a una IA:** No introduciría datos personales de pacientes, historiales médicos ni registros que contengan información confidencial. Si necesito utilizar ejemplos para consultar algo a la IA, utilizaría datos ficticios.
- **NIS2 o CRA:** Creo que NIS2 encaja mejor con ReservaSalud porque ofrece un servicio SaaS a clínicas del sector sanitario, mientras que un SaaS puro generalmente queda fuera del CRA. De todas formas, habría que conocer el tamaño de la empresa y la naturaleza exacta del servicio para determinar si NIS2 le resulta aplicable. Es lo que concluí en la Práctica 2: «La CRA regula el producto, NIS2 regula a la entidad y sus sistemas» (B2) y «Un SaaS puro no entra por sí solo» en la CRA (B12).
- **AI Act (IA de sugerencia de huecos):** Sugerir un hueco libre tiene poco riesgo porque la IA simplemente propone un horario y el usuario toma la decisión final. Si decidiera qué paciente debe ser atendido antes basándose en su estado de salud, podría afectar directamente a su atención médica y llegar a considerarse de alto riesgo. La clasificación se comprobará en el Lab 3.

## 3. Organización y roles  ·  Lab 2
<!-- Quién decide qué: RACI mínimo, CODEOWNERS, revisor asignado. -->

| Actividad | Autor | Revisor asignado (`himlary`) | Tech Lead (profesor) |
|---|---|---|---|
| Escribir código y pruebas | R/A | C | I |
| Revisar y aprobar un PR | C | R/A | I |
| Cambiar un umbral o un gate del plan | R | C | A |
| Decidir la arquitectura (ADR) | R | C | A |
| Corregir una vulnerabilidad en plazo | R/A | C | I |

R: hace el trabajo · A: responde del resultado · C: se le consulta · I: se le informa.

Creo que el autor no debería aprobar sus propios cambios porque es fácil pasar por alto errores en el código que uno mismo ha escrito. La revisión de otra persona permite detectar esos errores y comprobar que se cumplen los requisitos del plan.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2
<!-- Estilo, revisión, documentación y criterios de aceptación de un PR. -->

Un PR está terminado cuando cumple estas condiciones:

1. Todos los commits del PR deben seguir el formato Conventional Commits.
2. Cada PR debe estar asociado a un Issue mediante `Closes #`, salvo cambios menores de documentación o configuración y correcciones de vulnerabilidades gestionadas mediante avisos privados. En estos casos se deberá justificar la excepción.
3. Los gates G0, G1 y G2 deben haberse superado correctamente y el PR debe contar con la aprobación del revisor (G3).
4. Todas las pruebas de caracterización deben pasar. Si se modifica intencionadamente algún comportamiento, habrá que justificar el cambio en el PR y actualizar las pruebas correspondientes.
5. Si se ha utilizado IA, el autor debe haber revisado, entendido y probado el código generado, además de declarar su uso en el PR. Los commits los realizará siempre el propio autor.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3
<!-- Pirámide, tipos de prueba, cobertura, mutación, datos y entornos. -->

**Reparto:** Elegiría un reparto del 80 % de pruebas unitarias, 15 % de integración y 5 % de extremo a extremo. La mayoría de las reglas de negocio se pueden comprobar sin necesidad de levantar toda la infraestructura, lo que permite ejecutar las pruebas con mayor frecuencia. Además, mantendría el objetivo del RC-3 de conseguir una cobertura mínima del 80 % en dominio y aplicacion, con una ejecución de las pruebas unitarias inferior a 5 segundos.

**Qué se prueba en cada nivel:** En las unitarias probaría los horarios permitidos, las reservas en fin de semana y las 24 horas de antelación para cancelar. En las de integración comprobaría que las citas se guardan correctamente en PostgreSQL y que los avisos se reciben en Mailpit. En las de extremo a extremo probaría el proceso completo de reservar, consultar y cancelar una cita a través de la API.

**Situación actual:** Ahora mismo no se puede hacer este reparto porque la lógica de negocio está acoplada a la infraestructura. Como vimos en B.4 (ver la [bitácora](../lab2-bitacora.md)), si PostgreSQL no está disponible, ni siquiera podemos crear una instancia de ServicioCitas para comprobar una regla tan sencilla como la del fin de semana. Primero habría que separar estas dependencias.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)
<!-- Para cada gate: criterio, umbral, acción (hard/soft), responsable y evidencia (diapositivas 3.4.2 y 3.4.3). -->

| Gate | Criterio | Umbral | Acción | Responsable | Evidencia | Estado |
|---|---|---|---|---|---|---|
| G0 | Estilo, secretos y arquitectura antes de cada commit (Ruff, Gitleaks, import-linter) | 0 errores, 0 secretos, 0 contratos rotos | Hard a nivel local, aunque técnicamente se pueda saltar | El autor debe corregir los errores antes de realizar el commit | `.pre-commit-config.yaml`; E12a, E12b | Implantado (Lab 2) |
| G1 | Pruebas, SAST y SCA en cada PR (pytest, Semgrep, Trivy) | Todo en verde y 0 CVE altas o críticas con parche disponible | Hard | El autor debe corregir los problemas detectados antes de integrar el PR | Checks «G1 · Build, estilo, arquitectura y pruebas», «G1 · SAST (Semgrep)» y «G1 · SCA (Trivy)»; E13a, E13b, E14a | Implantado (Lab 2) |
| G2 | Calidad del código nuevo (SonarQube Cloud, «Sonar way») | 0 issues nuevos, cobertura ≥ 80 %, duplicación ≤ 3 % | Hard | El autor debe corregir los problemas de calidad hasta cumplir los umbrales establecidos | Check «G2 · SonarQube Cloud (Sonar way)»; E13b | Implantado (Lab 2) |
| G3 | Revisión humana (CODEOWNERS y ruleset) | 1 aprobación de otra persona | Hard | El revisor es responsable de aprobar el PR y el autor de corregir los problemas que este detecte | `.github/CODEOWNERS` y ruleset «main protegida»; E14b, E14c | Implantado (Lab 2) |
| G4 | Se define en el Lab 4 | — | — | — | — | Planificado (Lab 4) |
| G5 | Se define en el Lab 3 | — | — | — | — | Planificado (Lab 3) |
| G6 | Se define en el Lab 5 | — | — | — | — | Planificado (Lab 5) |

Pondría los cuatro primeros como bloqueantes, ya que no tendría mucho sentido establecer unos requisitos de calidad y después permitir que se integren cambios que no los cumplan. G0, a diferencia de los demás, no garantiza por sí solo el bloqueo.

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4
<!-- SAST, SCA, secretos y plazos de corrección por severidad. -->

### Plazos de corrección

| Severidad | Plazo |
|---|---|
| Crítica | 48 horas |
| Alta | 7 días |
| Media | 30 días |
| Baja | 90 días |

- **Media y baja:** Pondría un plazo de 30 días para las vulnerabilidades medias y de 90 días para las bajas. Creo que son plazos razonables para organizar el trabajo del equipo sin dejar de priorizar las vulnerabilidades altas y críticas.
- **Inicio del plazo:** El plazo empezaría a contar desde la detección de la vulnerabilidad, no desde su confirmación. De esta forma se evita que un retraso en su análisis amplíe el plazo de corrección.
- **Excepciones:** Si no se puede corregir dentro del plazo, el autor deberá justificar el motivo, proponer medidas temporales para reducir el riesgo y establecer una nueva fecha de resolución. La excepción deberá ser aprobada por el Tech Lead y quedar documentada en el aviso de seguridad privado de GitHub.

### Controles

| Riesgo | Control | Dónde |
|---|---|---|
| Secretos en el código | Gitleaks | G0 |
| Código inseguro | Semgrep, con reglas públicas y propias del proyecto | G1 |
| Dependencias vulnerables | Trivy y Dependabot | G1 y GitHub |
| Problemas nuevos de seguridad | SonarQube Cloud | G2 |
| Acciones de GitHub manipuladas | Versiones fijadas por SHA | Workflow |
| Vulnerabilidades sin corregir | Avisos de seguridad privados | GitHub |

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

| Métrica | v0.9 (línea base) | v1.0.0 | Fuente |
|---|---|---|---|
| Líneas de código | 622 (216 de la aplicación) | 381 (solo `src/`) | E4; SonarQube Cloud |
| Mantenibilidad | A | A | E4; SonarQube Cloud |
| Deuda técnica | 36 min | 0 min | E4; SonarQube Cloud |
| Ratio de deuda técnica | 0,2 % | 0,0 % | E4; SonarQube Cloud |
| Avisos de seguridad | 9 (calificación E) | 0 (calificación A) | E4; SonarQube Cloud |
| Duplicación | 0,0 % | 0,0 % | E4; SonarQube Cloud |
| V(G) máxima | 13 (`reservar`) | 8 (`validar_solicitud`) | E5; Ruff |
| Puntuación de hotspot de `servicio_citas.py` | 240 | No aplica: archivo eliminado (#17) | E5 |
| Cambios de `servicio_citas.py` hechos por una sola persona | 80 % | No aplica: archivo eliminado (#17) | E5 |
| Pruebas unitarias | 0 | 24 | Repositorio |
| Pruebas de caracterización | 1 (ejemplo) | 34 | Repositorio |
| Cobertura | No medida | 99,3 % | SonarQube Cloud |

Columna v1.0.0 medida el 2026-12-28 sobre el commit `d7bda1c`.

**¿Qué ha mejorado de verdad entre la 0.9 y la 1.0.0?** Ha mejorado la mantenibilidad, la seguridad y la facilidad para realizar pruebas. La complejidad ciclomática máxima ha pasado de 13 a 8, se ha corregido la vulnerabilidad de inyección SQL y hemos pasado de no tener pruebas unitarias a tener 24 que se ejecutan sin Docker en 0,37 segundos, con una cobertura del 100 % en dominio y aplicación.

**¿Qué cifras no se pueden comparar directamente?** No se pueden comparar directamente las líneas de código (622 frente a 381) ni la deuda técnica (36 minutos frente a 0 minutos), porque en la versión 0.9 SonarQube analizaba todo el repositorio, incluyendo las pruebas y los scripts, mientras que en la versión 1.0.0 solo analiza el código de la aplicación (`src/`). Para saber si realmente han mejorado estas métricas, tendríamos que analizar ambas versiones utilizando el mismo alcance.

**La aplicación tiene ahora más líneas que antes. ¿Es peor por eso?** No. La refactorización ha introducido interfaces, adaptadores y una separación de responsabilidades que requieren más líneas de código. Aunque la aplicación sea más grande, ahora es más fácil de entender, mantener, modificar y probar. Tener menos líneas no implica necesariamente tener un código de mayor calidad.

## 13. Riesgos  ·  Lab 2
<!-- Riesgos de calidad identificados, probabilidad, impacto y mitigación. -->

| ID | Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|---|
| R-1 | Bus factor: una sola persona hizo el 80 % de los cambios de `servicio_citas.py` | Media | Alto | Revisión obligatoria de los PR por otra persona y documentación de las decisiones de arquitectura mediante ADR. |
| R-2 | Citas solapadas para un mismo profesional | Alta | Alto | Corregir la lógica de disponibilidad y añadir pruebas que comprueben el solapamiento de citas teniendo en cuenta su duración. |
| R-3 | Regresiones durante la refactorización | Alta | Alto | Crear pruebas de caracterización antes de modificar la función reservar y ejecutar las pruebas después de cada cambio. |
| R-4 | Pruebas dependientes de la fecha real | Alta | Medio | Separar la dependencia del reloj del sistema para poder fijar la fecha y la hora durante las pruebas. |

El riesgo que más me preocupa es el de las citas solapadas porque es un problema que ya existe en la aplicación y que puede afectar directamente a los pacientes y a la organización de las consultas.

## 14. Mejora continua y revisión  ·  Lab 2
<!-- Frecuencia de revisión, quién aprueba y dónde queda el historial. -->

- **Frecuencia:** Revisaría el plan al finalizar cada laboratorio (Labs 3, 4 y 5). También realizaría una revisión extraordinaria si se detecta una vulnerabilidad crítica, se produce un incidente en producción o alguno de los gates falla de forma recurrente.
- **Aprobación:** El autor propondrá los cambios, el revisor los revisará y el Tech Lead será el responsable de aprobarlos.
- **Historial:** Todos los cambios del plan se realizarán mediante PR y quedarán registrados en el historial de Git. Además, se actualizará la tabla de versiones del documento indicando la fecha, el autor y un resumen de los cambios realizados.
