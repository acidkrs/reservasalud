# ADR-0003: Eliminar la dependencia python-multipart

- **Estado:** aceptada
- **Fecha:** 2026-12-28
- **Decisores:** autor (propone), revisor asignado (consultado) y Tech Lead (aprueba)

## Contexto

Trivy ha bloqueado el pipeline al detectar cuatro vulnerabilidades en la dependencia `python-multipart`. Tras revisar el código, el historial de Git y las dependencias, he comprobado que se añadió para una funcionalidad de subida de justificantes médicos que fue aplazada, que actualmente no se utiliza y que ninguna otra dependencia instalada la requiere según la información obtenida.

| Dato | Resultado |
|---|---|
| Versión instalada | 0.0.17 |
| Vulnerabilidades altas ([E13a](../evidencias/lab2/E13a_20261228T144824Z.txt)) | CVE-2024-53981, CVE-2026-24486, CVE-2026-42561 y CVE-2026-53539 |
| Versión que corrige las cuatro | 0.0.30 |
| Usos en `src/` | Ninguno |
| Commit que la añadió | `af6ec61` («wip justificantes») |

## Opciones consideradas

| Opción | Ventaja | Inconveniente |
|---|---|---|
| 1. Actualizar a la versión 0.0.30 o posterior | Corrige las cuatro vulnerabilidades y mantiene la dependencia disponible. | Seguimos manteniendo una dependencia innecesaria que podría presentar nuevas vulnerabilidades. |
| 2. Eliminar la dependencia | Reduce la superficie de ataque y evita tener que mantener una dependencia que no utilizamos. | Habrá que incorporarla de nuevo si se retoma la funcionalidad de subida de justificantes. |
| 3. Aceptar el riesgo y documentarlo | Evita realizar cambios en las dependencias actuales. | Mantiene vulnerabilidades conocidas sin aportar ningún beneficio funcional. |

## Decisión

Elijo eliminar la dependencia porque actualmente no aporta ninguna funcionalidad a la aplicación. Actualizarla resolvería las vulnerabilidades actuales, pero tendríamos que volver a dedicar tiempo a corregirlas si aparecieran nuevas CVE. No tiene sentido mantener ese riesgo ni asumir ese coste para una dependencia que no utilizamos.

## Consecuencias

- **Positivas:** Reduce la superficie de ataque y evita tener que mantener una dependencia que no utilizamos.
- **Negativas (lo que aceptamos pagar):** Habrá que incorporarla de nuevo si se retoma la funcionalidad de subida de justificantes.
- **Cómo sabremos si nos equivocamos:** Sabré que me he equivocado si, después de eliminar la dependencia, alguna prueba falla o el pipeline detecta errores relacionados con su ausencia. En ese caso, revisaría qué funcionalidad la necesita y volvería a incorporarla utilizando una versión sin las vulnerabilidades conocidas.
