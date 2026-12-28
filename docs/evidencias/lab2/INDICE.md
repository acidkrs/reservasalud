# Índice de evidencias · Lab 2 · E232

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo | [E1_20261226T161338Z.txt](E1_20261226T161338Z.txt) | `35b8d0d` | [PR #5](https://github.com/acidkrs/reservasalud/pull/5) |
| E2 | Push directo a main rechazado por el ruleset | [E2_20261226T161402Z.txt](E2_20261226T161402Z.txt) | `68544b0` | [PR #5](https://github.com/acidkrs/reservasalud/pull/5) |
| E2b | Ruleset activo en el repositorio | [E2b_20261226T161751Z.txt](E2b_20261226T161751Z.txt) | `4065bdb` | [PR #5](https://github.com/acidkrs/reservasalud/pull/5) |
| E3 | Reserva creada, historial y SMS en Mailpit | [E3_20261226T164234Z.txt](E3_20261226T164234Z.txt) | `817ffe1` | [PR #6](https://github.com/acidkrs/reservasalud/pull/6) |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261226T172411Z.txt](E4_20261226T172411Z.txt) | `7569a0e` | [PR #7](https://github.com/acidkrs/reservasalud/pull/7) |
| E5 | Hotspots y bus factor del historial; V(G) con Ruff | [E5_20261226T173821Z.txt](E5_20261226T173821Z.txt) | `7569a0e` | [PR #7](https://github.com/acidkrs/reservasalud/pull/7) |
| E7a | Prueba de inyección SQL en rojo antes de corregir | [E7a_20261226T192212Z.txt](E7a_20261226T192212Z.txt) | `c437d4e` | [PR #13](https://github.com/acidkrs/reservasalud/pull/13) |
| E7b | Prueba de inyección SQL en verde tras la consulta parametrizada | [E7b_20261226T192429Z.txt](E7b_20261226T192429Z.txt) | `b1ac5db` | [PR #13](https://github.com/acidkrs/reservasalud/pull/13) |
| E6 | Suite de caracterización completa en verde | [E6_20261226T192438Z.txt](E6_20261226T192438Z.txt) | `b1ac5db` | [PR #13](https://github.com/acidkrs/reservasalud/pull/13) |
| E8 | Revisión de `servicio_citas.py` hecha por una IA, sin retocar | [E8_revision-ia.md](E8_revision-ia.md) | `fb0e2dc` | En un chat |
| E9 | Refactorización por pasos y caracterización en verde sin el servicio heredado | [E9_20261228T134618Z.txt](E9_20261228T134618Z.txt) | `8b19035` | [PR #17](https://github.com/acidkrs/reservasalud/pull/17) |
| E10a | Medición: cinco ejecuciones de cada suite | [E10a_20261228T135930Z.txt](E10a_20261228T135930Z.txt) | `5be68bb` | [PR #19](https://github.com/acidkrs/reservasalud/pull/19) |
| E10b | Pruebas unitarias en verde con Docker parado | [E10b_20261228T140020Z.txt](E10b_20261228T140020Z.txt) | `5be68bb` | [PR #19](https://github.com/acidkrs/reservasalud/pull/19) |
| E11a | Prueba de fuego: dos contratos rotos | [E11a_20261228T141745Z.txt](E11a_20261228T141745Z.txt) | `b276580` | [PR #21](https://github.com/acidkrs/reservasalud/pull/21) |
| E11b | Tres contratos de arquitectura cumplidos | [E11b_20261228T141816Z.txt](E11b_20261228T141816Z.txt) | `b276580` | [PR #21](https://github.com/acidkrs/reservasalud/pull/21) |
| E13a | G1 en rojo: Trivy bloquea la CVE de python-multipart | [E13a_20261228T144824Z.txt](E13a_20261228T144824Z.txt) | `d9a0d00` | [Ejecución del pipeline](https://github.com/acidkrs/reservasalud/actions/runs/52318447259) |
| E13b | G1 y G2 en verde: cuatro checks superados | [E13b_20261228T145548Z.txt](E13b_20261228T145548Z.txt) | `d8706d8` | [Ejecución del pipeline](https://github.com/acidkrs/reservasalud/actions/runs/52319845400) |
| E12a | G0: Gitleaks bloquea un secreto | [E12a_20261228T152937Z.txt](E12a_20261228T152937Z.txt) | `b2f6eaa` | [PR #29](https://github.com/acidkrs/reservasalud/pull/29) |
| E12b | G0: import-linter bloquea un import prohibido | [E12b_20261228T153002Z.txt](E12b_20261228T153002Z.txt) | `b2f6eaa` | [PR #29](https://github.com/acidkrs/reservasalud/pull/29) |
| E14a | G1: Semgrep bloquea SQL construido con cadenas | [E14a_20261228T153401Z.txt](E14a_20261228T153401Z.txt) | `846f55c` | [PR #26](https://github.com/acidkrs/reservasalud/pull/26) y [ejecución](https://github.com/acidkrs/reservasalud/actions/runs/52326895737) |
| E14b | G3: la fusión sin aprobación se rechaza | [E14b_20261228T153743Z.txt](E14b_20261228T153743Z.txt) | `7ccb364` | [PR #27](https://github.com/acidkrs/reservasalud/pull/27) |
| E14c | G3: estado del PR sin aprobación | [E14c_20261228T153752Z.txt](E14c_20261228T153752Z.txt) | `7ccb364` | [PR #27](https://github.com/acidkrs/reservasalud/pull/27) |
| E15 | Release v1.0.0 con notas y paquete de evidencias | [E15_20261228T160511Z.txt](E15_20261228T160511Z.txt) | `70a4a05` | [Release v1.0.0](https://github.com/acidkrs/reservasalud/releases/tag/v1.0.0) |
