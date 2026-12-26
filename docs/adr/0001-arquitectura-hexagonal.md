# ADR-0001: Refactorizar citas-api a puertos y adaptadores

- **Estado:** aceptada
- **Fecha:** 2026-12-26
- **Decisores:** autor (propone), revisor asignado (consultado) y Tech Lead (aprueba)

## Contexto

Actualmente, la lógica de negocio está demasiado acoplada a la infraestructura, lo que dificulta tanto las pruebas como el mantenimiento. Incluso para comprobar una regla de negocio sencilla necesitamos tener PostgreSQL disponible.

Datos medidos en la Parte C (ver la [bitácora](../lab2-bitacora.md) y las evidencias [E4](../evidencias/lab2/E4_20261226T172411Z.txt) y [E5](../evidencias/lab2/E5_20261226T173821Z.txt)):

| Dato | Valor |
|---|---|
| V(G) de `reservar` | 13 |
| Puntuación de hotspot de `servicio_citas.py` | 240, frente a 15 de `main.py` |
| Cambios de `servicio_citas.py` hechos por una sola persona | 80 % |
| Dependencias externas creadas dentro de `ServicioCitas` | 3: PostgreSQL, SMTP y reloj del sistema |
| Pruebas unitarias | 0 |

## Opciones consideradas

1. **Puertos y adaptadores:** permite probar las reglas de negocio de forma independiente, aunque requiere crear más interfaces y archivos.
2. **Capas clásicas sin inversión de dependencias:** mejora la organización del código con menos esfuerzo de refactorización, pero mantiene la dependencia de la infraestructura.
3. **No refactorizar y probar solo de extremo a extremo:** evita el esfuerzo y el riesgo inicial de modificar el código existente, pero mantiene los problemas actuales y obliga a utilizar Docker para ejecutar las pruebas.

## Decisión

Elijo la opción 1 porque, a diferencia de la 2, permite separar realmente la lógica de negocio de la infraestructura. La opción 3 tampoco resolvería los problemas de mantenibilidad ni permitiría cumplir los objetivos de las pruebas unitarias establecidos en el [plan](../quality/PLAN-ACS.md).

## Consecuencias

- **Positivas:** mayor facilidad para probar, mantener y modificar el código, además de poder sustituir componentes de infraestructura sin modificar las reglas de negocio.
- **Negativas (lo que aceptamos pagar):** más archivos, interfaces y tiempo de desarrollo inicial, además de la necesidad de familiarizarse con esta arquitectura.
- **Cómo sabremos si nos equivocamos:** reconsideraría la decisión si, una vez terminada la refactorización, no conseguimos ejecutar las pruebas unitarias sin Docker en menos de 5 segundos, alcanzar una cobertura mínima del 80 % en dominio y aplicación o reducir la complejidad ciclomática de todas las funciones a un máximo de 10.
