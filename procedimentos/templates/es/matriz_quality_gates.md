<!--
VDSE · Matriz de quality gates · POP-04 Pipeline de CI/CD
Instrucciones para agentes de código:
- Al modificar el pipeline, mantenga esta matriz actualizada en el mismo pull request.
- Nunca desactive un gate obligatorio sin una excepción aprobada y registrada.
-->

# Matriz de quality gates · [producto]

| Etapa | Verificación | Obligatoria a partir del nivel | ¿Bloquea? | Evidencia |
|---|---|---|---|---|
| Commit | Lint y pruebas unitarias | 2 | Sí | Log del pipeline |
| Commit | Escaneo de secretos | 2 | Sí | Informe |
| Commit | SAST | 3 | Sí, alertas críticas | Informe |
| Build | Artefacto versionado (SemVer) | 2 | Sí | Registro del artefacto |
| Build | Escaneo de dependencias | 2 | Sí, vulnerabilidades críticas | Informe |
| Build | SBOM | 4 | Sí | Archivo SBOM |
| Build | Procedencia (SLSA) | 5 | Sí | Atestación de procedencia |
| Integración | Pruebas de integración, contrato y aceptación | 3 | Sí | Informe |
| Integración | Evals, si hay IA | 3 | Sí, por debajo del umbral | Informe |
| Staging | End-to-end, accesibilidad, DAST, rendimiento | 3 | Sí | Informes |
| Aprobación | Gate humano o aprobación por evidencia | 2 | Sí | Registro de aprobación |
| Producción | Canary, pruebas de humo, monitoreo de SLO | 4 | Revierte si falla | Registro del canary |

## Excepciones
| Fecha | Gate | Motivo | Aprobado por | Plazo para corregir |
|---|---|---|---|---|

---
Plantilla del VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciada bajo CC BY-NC 4.0 (uso no comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.es
