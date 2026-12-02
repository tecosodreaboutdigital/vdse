<!--
VDSE · Plan de rollback · POP-03 y POP-05
Instrucciones para agentes de código:
- Describa pasos ejecutables, en orden, con comandos o enlaces al pipeline.
- Si el cambio modifica datos o el esquema, describa cómo restaurar el estado anterior.
-->

# Plan de rollback · [CR o release]

| Campo | Valor |
|---|---|
| Versión actual | [x.y.z] |
| Versión de retorno | [x.y.z] |
| Responsable | [nombre] |
| Tiempo máximo para revertir | [minutos] |

## Criterio objetivo para revertir
[Ej.: tasa de errores por encima del SLO durante 5 minutos, o falla en una prueba de humo]

## Mecanismo
- [ ] Desactivar feature flag: [nombre]
- [ ] Volver a desplegar la versión anterior mediante el pipeline
- [ ] Restaurar datos o esquema: [procedimiento]

## Pasos
1. [paso]
2. [paso]
3. Verificar las pruebas de humo y los indicadores después de la reversión

## Ensayo
- Fecha del ensayo en staging: [AAAA-MM-DD] · Resultado: [ok / ajustes]

## Comunicación
[A quién avisar y por qué canal]

---
Plantilla del VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciada bajo CC BY-NC 4.0 (uso no comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.es
