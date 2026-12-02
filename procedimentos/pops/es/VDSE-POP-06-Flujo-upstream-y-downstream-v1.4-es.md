---
documento: VDSE-POP-06
titulo: "Flujo upstream y downstream"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-fluxo
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-06 · Flujo upstream y downstream
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-06 · Flujo upstream y downstream

Procedimiento Operativo Estándar del VDSE · Dimensión 08 · Integración, entrega y release, con las dimensiones 10 y 12

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-06 (sustitúyalo por el código de su organización) |
| Título | Flujo upstream y downstream |
| Proceso en la escala VDSE | Dimensión 08 · Integración, entrega y release, con las dimensiones 10 y 12 |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Hacer visible y medir el flujo de trabajo del pedido a la operación, limitando el trabajo en curso para reducir colas, lead time y variabilidad.

## 2. Alcance

El upstream, que va del descubrimiento a la priorización, y el downstream, que va de la integración a la operación, de cada producto. Este POP vincula el ciclo de seis etapas del Framework con las métricas DORA de la dimensión 08.

## 3. Términos y definiciones

- **Upstream y downstream.** En el flujo de valor, upstream es lo que viene antes del código (descubrimiento, especificación, priorización) y downstream es lo que viene después (integración, entrega, operación).
- **WIP.** Work in progress, o trabajo en curso: cantidad de ítems iniciados y aún no concluidos.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Equipo de producto | [nombre y cargo] |
| Aprueba | Product owner, que define la prioridad | [nombre y cargo] |
| Audita | Calidad u oficina de proyectos | [nombre y cargo] |

## 5. Entradas

- Etapas del ciclo VDSE, de Descubrir a Aprender
- Backlog priorizado
- Capacidad del equipo
- Métricas DORA disponibles

## 6. Procedimiento

1. **Mapear el flujo.** Representar las etapas del ciclo como columnas visibles, del pedido a producción.  
   Registro generado: Tablero de flujo. Exigido a partir del nivel 3.
2. **Limitar el trabajo en curso.** Definir un límite de WIP por columna según la capacidad[1].  
   Registro generado: Límites registrados en el tablero. Exigido a partir del nivel 3.
3. **Tirar del trabajo.** Iniciar un ítem solo cuando haya espacio en la columna y marcar los ítems bloqueados.  
   Registro generado: Historial de movimientos. Exigido a partir del nivel 3.
4. **Registrar fechas.** Registrar el inicio y el fin de cada ítem en cada etapa.  
   Registro generado: Fechas por ítem. Exigido a partir del nivel 2.
5. **Medir.** Calcular el lead time y la variabilidad del pedido a producción y las métricas DORA en el downstream[2].  
   Registro generado: Informe de métricas. Exigido a partir del nivel 4.
6. **Analizar la restricción.** Discutir las colas y los cuellos de botella en la retrospectiva y actuar sobre la restricción principal.  
   Registro generado: Acta de retrospectiva. Exigido a partir del nivel 3.
7. **Ajustar los límites.** Reducir los límites cuando se cumplan con holgura.  
   Registro generado: Historial de límites. Exigido a partir del nivel 4.

## 7. Criterios de salida

- Tablero de flujo actualizado
- Lead time y variabilidad calculados en el período
- Acciones de mejora con responsable y plazo

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Backlog único
- [ ] Fechas de inicio y fin registradas por ítem

### Nivel 3 · Definido

- [ ] Gates registrados
- [ ] Flujo visible del pedido a producción, con límites de WIP por etapa

### Nivel 4 · Medido

- [ ] Métricas DORA monitoreadas
- [ ] Lead time y variabilidad medidos de punta a punta

### Nivel 5 · Optimizado

- [ ] Decisiones de portafolio alimentadas por evidencia continua
- [ ] Experimentos de mejora del flujo con resultado registrado

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| Tablero de flujo | Historial de ítems, columnas y límites | [sistema o carpeta] | [plazo] | [rol] |
| Fechas por ítem | Inicio y fin en cada etapa | [sistema o carpeta] | [plazo] | [rol] |
| Informe de métricas | Lead time, variabilidad, throughput y DORA en el período | [sistema o carpeta] | [plazo] | [rol] |
| Actas de retrospectiva | Restricción analizada y acciones definidas | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Lead time del pedido a producción y su variabilidad | [definir] | [mensual] | [rol] |
| Throughput por período | [definir] | [mensual] | [rol] |
| WIP medio por etapa | [definir] | [mensual] | [rol] |
| Tiempo de bloqueo | [definir] | [mensual] | [rol] |
| Las cinco métricas DORA | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Mapear el flujo | Tablero de flujo | ISO/IEC/IEEE 12207 6.3.2 (evaluación y control del proyecto) | Nivel 3 |
| 2. Limitar el trabajo en curso | Límites registrados en el tablero | ISO/IEC/IEEE 12207 6.3.2 | Nivel 3 |
| 3. Tirar del trabajo | Historial de movimientos | ISO/IEC/IEEE 12207 6.3.2 | Nivel 3 |
| 4. Registrar fechas | Fechas por ítem | ISO 9001 9.1 (seguimiento, medición, análisis y evaluación) | Nivel 2 |
| 5. Medir | Informe de métricas | ISO/IEC/IEEE 12207 6.3.7 (medición) · ISO 9001 9.1 | Nivel 4 |
| 6. Analizar la restricción | Acta de retrospectiva | ISO 9001 10.2 | Nivel 3 |
| 7. Ajustar los límites | Historial de límites | ISO 9001 10.1 (mejora continua) | Nivel 4 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Plantilla de POP · archivo `procedimentos/templates/es/modelo_pop.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Definition of Done por nivel · archivo `procedimentos/templates/es/definition_of_done_por_nivel.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita · METR, 2025: percepción de ganancia distinta de la ganancia medida** (C33, paso 5). Lección: Medir con una línea de base en lugar de confiar en la impresión. Fuente: METR, 2025 https://arxiv.org/abs/2507.09089
- **Haz · BBC Worldwide, 2012: límites de WIP a partir de la restricción y lead time medido** (C45, pasos 1, 2, 3, 4, 5, 6, 7). Lección: Derive el límite de WIP de la etapa que es la restricción y mida el lead time con inicio y fin definidos. Fuente: Middleton y Joyce, IEEE Transactions on Engineering Management, 2012 (versión revisada por pares en el repositorio de la Queen's University Belfast) https://pureadmin.qub.ac.uk/ws/files/724967/Lean%20Software%20Management%20BBC%20Worldwide%20Case%20Study%20Feb%202011.pdf
- **Haz · Siemens Health Services, 2014: flujo continuo con límite de WIP en lugar de velocidad** (C46, pasos 2, 3, 4, 5, 6). Lección: Limite el trabajo en curso y haga seguimiento de los percentiles del tiempo de ciclo para que la entrega sea previsible. Fuente: Siemens Health Services (Bennet Vallet), InfoQ, Kanban at Scale https://www.infoq.com/articles/kanban-siemens-health-services
- **Haz · DORA: límites de trabajo en curso y variabilidad del lead time** (C47, pasos 1, 2, 3, 5, 6, 7). Lección: Use el límite de WIP para exponer obstáculos y haga seguimiento del promedio y la variabilidad del lead time. Fuente: DORA, Capabilities: Work in process limits https://dora.dev/capabilities/wip-limits/
- **Evita → Haz · Banco Central de Brasil, 2025: el MED 2.0 rastrea los fondos más allá de la primera cuenta** (C60, pasos 5, 6). Lección: Mida la efectividad de cada mecanismo en producción y ajuste el diseño cuando los datos muestren dónde deja de alcanzar el problema. Fuente: Banco Central de Brasil, Voto 105/2025-BCB (MED y claves Pix) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[5]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[6], el CMMI[7] y el MPS.BR[8], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO 9001:2026, cláusula 9.1[3]; ISO/IEC/IEEE 12207:2026, procesos 6.3.2 y 6.3.7[4]; DORA[2].

1. DORA. Work in process limits. https://dora.dev/capabilities/wip-limits/
2. DORA. DORA’s software delivery performance metrics. https://dora.dev/guides/dora-metrics/
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
5. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
6. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
7. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
8. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

## 16. Historial de revisiones

| Versión | Fecha | Descripción del cambio | Responsable |
|---|---|---|---|
| VDSE 1.4 | 2026-12-01 | Plantilla publicada por el VDSE. | Fernando “Teco” Sodré · About Digital Inovação em Negócios |
| [1.0] | [AAAA-MM-DD] | [Adaptación para la organización] | [nombre] |

## 17. Aprobación

| Rol | Nombre | Firma | Fecha |
|---|---|---|---|
| Elaborado por |  |  |  |
| Revisado por |  |  |  |
| Aprobado por |  |  |  |

---

VDSE-POP-06 · Flujo upstream y downstream · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-fluxo
