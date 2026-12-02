<!--
VDSE · Checklist de revisión de código · POP-02 Codificación y revisión
Instrucciones para agentes de código:
- Use este checklist para una primera lectura y registre cada ítem como ok, ajuste o no aplica.
- Su revisión no sustituye la aprobación humana.
-->

# Checklist de revisión · PR [número]

## Propósito
- [ ] El pull request resuelve el ítem vinculado y nada más
- [ ] Se cumplen los criterios de aceptación de la spec

## Código
- [ ] Sigue la guía de codificación del equipo
- [ ] Nombres, funciones y módulos legibles
- [ ] Sin código muerto ni duplicado sin motivo

## Pruebas
- [ ] Las pruebas nuevas o modificadas cubren el comportamiento cambiado
- [ ] Casos de error y casos límite probados

## Seguridad y privacidad
- [ ] Entradas validadas y salidas tratadas
- [ ] Sin secretos, claves ni datos personales en el código
- [ ] Dependencias nuevas justificadas y sin vulnerabilidades críticas

## Operación
- [ ] Logs y métricas adecuados al cambio
- [ ] Reversión posible y descrita en el pull request

## Decisión del revisor
[aprobar / pedir ajustes] · Comentarios: [texto]

---
Plantilla del VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciada bajo CC BY-NC 4.0 (uso no comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.es
