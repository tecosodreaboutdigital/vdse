<!--
VDSE · Solicitud de cambio (CR) · POP-03 Gestión de cambios
Instrucciones para agentes de código:
- Complete a partir del pull request, la spec y el inventario de servicios.
- No clasifique como estándar un cambio que no esté en la lista de cambios preaprobados.
- No registre la aprobación: la aprobación es humana y nominal.
-->

# CR-[número] · [título corto]

| Campo | Valor |
|---|---|
| Solicitante | [nombre y rol] |
| Fecha de apertura | [AAAA-MM-DD] |
| Servicio o producto | [nombre] |
| Clase | [estándar / normal / de emergencia] |
| Ítem vinculado | [backlog, incidente o pull request] |

## Descripción y motivo
[Qué cambia y por qué]

## Evaluación de impacto y riesgo
- Servicios e integraciones afectados: [lista]
- Datos afectados: [ninguno / cuáles]
- Usuarios afectados: [quiénes y cuántos]
- Riesgo: [bajo / medio / alto] · Justificación: [texto]
- Ventana de ejecución, si es necesaria: [fecha y horario]

## Plan de ejecución
[Pasos, siempre mediante el pipeline]

## Plan de reversión
- Mecanismo: [revert / feature flag / restauración]
- Criterio objetivo para revertir: [ej.: tasa de errores por encima del SLO durante 5 min]
- Plan de rollback: [enlace]

## Aprobación
| Rol | Nombre | Fecha | Decisión |
|---|---|---|---|
| Revisor o responsable del servicio | | | |

## Resultado
- Ejecutado el: [fecha y hora] · Versión: [x.y.z]
- Verificación: [pruebas de humo e indicadores]
- Resultado: [éxito / revertido] · Post-mortem: [enlace, si hubo falla]

---
Plantilla del VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciada bajo CC BY-NC 4.0 (uso no comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.es
