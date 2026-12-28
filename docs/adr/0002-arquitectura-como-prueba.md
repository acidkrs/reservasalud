# ADR-0002: Comprobar la arquitectura con contratos de import-linter

- **Estado:** aceptada
- **Fecha:** 2026-12-28
- **Decisores:** autor (propone), revisor asignado (consultado) y Tech Lead (aprueba)

## Contexto

Con el tiempo, alguien podría introducir dependencias de infraestructura en el dominio para resolver un problema rápidamente. Si nadie comprueba estas dependencias, podríamos volver a tener los mismos problemas de acoplamiento que teníamos antes de la refactorización ([ADR-0001](0001-arquitectura-hexagonal.md)).

Datos de la Parte H:

| Situación | Contratos | Evidencia |
|---|---|---|
| Dos imports prohibidos en `dominio/modelos.py` | 1 cumplido y 2 rotos | [E11a](../evidencias/lab2/E11a_20261228T141745Z.txt) |
| Código actual | 3 cumplidos y 0 rotos | [E11b](../evidencias/lab2/E11b_20261228T141816Z.txt) |

## Opciones consideradas

| Opción | Ventaja | Inconveniente |
|---|---|---|
| 1. import-linter | Detecta automáticamente dependencias directas e indirectas. | Requiere mantener la configuración y los contratos. |
| 2. Revisión manual en cada PR | No requiere herramientas adicionales. | El revisor puede pasar por alto alguna dependencia. |
| 3. Prueba propia con `ast` | Permite personalizar las comprobaciones. | Requiere desarrollar y mantener el código que analiza las dependencias. |
| 4. No hacer nada | No supone ningún esfuerzo adicional. | No existe ningún control que garantice el cumplimiento de la arquitectura. |

## Decisión

Elijo import-linter porque permite automatizar las comprobaciones sin depender únicamente del revisor ni tener que desarrollar una herramienta propia. La prueba de fuego ha demostrado que también es capaz de detectar dependencias indirectas.

## Consecuencias

- **Positivas:** Podemos detectar incumplimientos de la arquitectura antes de incorporar cambios a la rama principal.
- **Negativas (lo que aceptamos pagar):** Se podrían utilizar excepciones mediante `ignore_imports` para evitar que determinados incumplimientos sean detectados.
- **Cómo sabremos si nos equivocamos:** Establecería un máximo de cero excepciones. Si fuera necesario introducir alguna, revisaría los contratos y justificaría el cambio mediante una ADR.
