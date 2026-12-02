---
documento: VDSE-POP-03
titulo: "Gestión de cambios"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-mudancas
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-03 · Gestión de cambios
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-03 · Gestión de cambios

Procedimiento Operativo Estándar del VDSE · Dimensión 08 · Integración, entrega y release

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-03 (sustitúyalo por el código de su organización) |
| Título | Gestión de cambios |
| Proceso en la escala VDSE | Dimensión 08 · Integración, entrega y release |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Garantizar que todo cambio en producción sea registrado, clasificado, evaluado en cuanto a impacto y riesgo, aprobado por quien tiene autoridad y reversible.

## 2. Alcance

Cambios de código, configuración, infraestructura, datos y modelos de IA que afectan a producción, incluidos los cambios de emergencia.

## 3. Términos y definiciones

- **Comité de cambios.** Grupo que evalúa o coordina cambios entre equipos, también llamado CAB, change advisory board.
- **DORA.** DevOps Research and Assessment. Programa de investigación, hoy en Google Cloud, que define las métricas de desempeño de entrega de software.
- **Feature flag.** Interruptor que activa o desactiva una funcionalidad en producción sin un nuevo despliegue, lo que permite una liberación gradual y una reversión rápida.
- **Post-mortem.** Análisis sin culpables de un incidente: qué ocurrió, por qué ocurrió y qué acciones evitan que se repita.
- **Prueba de humo.** Verificación rápida de lo esencial justo después de un despliegue, para confirmar que el sistema está en pie.
- **Rollback.** Reversión a una versión o configuración anterior, conocida y estable.
- **SLO.** Service Level Objective. Meta de confiabilidad de un servicio, como disponibilidad o latencia.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Equipo responsable del servicio, a partir de la CR abierta por el solicitante | [nombre y cargo] |
| Aprueba | Revisor par en los cambios de bajo riesgo; responsable del servicio en los de alto riesgo. El comité de cambios coordina los cambios entre equipos | [nombre y cargo] |
| Audita | Calidad o auditoría interna | [nombre y cargo] |

## 5. Entradas

- Clases de cambio y criterios de riesgo publicados
- Pull request o CR
- Plan de rollback
- Calendario de cambios, cuando haya dependencia entre equipos

## 6. Procedimiento

1. **Registrar.** Abrir la CR, o usar el propio pull request como registro, con descripción, motivo e ítem vinculado.  
   Registro generado: CR o pull request. Exigido a partir del nivel 2.
2. **Clasificar.** Encuadrar el cambio como estándar (preaprobado, de bajo riesgo y repetible), normal o de emergencia, según criterios publicados.  
   Registro generado: Clase registrada en la CR. Exigido a partir del nivel 3.
3. **Evaluar impacto y riesgo.** Indicar los servicios, datos, usuarios, aspectos de seguridad y dependencias afectados y, si es necesario, la ventana de ejecución.  
   Registro generado: Evaluación de riesgo. Exigido a partir del nivel 3.
4. **Planificar la reversión.** Definir un rollback probado o la desactivación mediante feature flag, con un criterio objetivo para revertir.  
   Registro generado: Plan de rollback. Exigido a partir del nivel 3.
5. **Aprobar.** Registrar la aprobación de una persona con autoridad y distinta de quien ejecuta. La investigación DORA indica que la revisión por pares registrada en la plataforma cumple con la segregación de funciones y que las aprobaciones externas pesadas tienden a retrasar la entrega, sin evidencia de que reduzcan la tasa de fallas[1].  
   Registro generado: Aprobación nominal registrada. Exigido a partir del nivel 2.
6. **Ejecutar mediante el pipeline.** Desplegar solo mediante el pipeline, con monitoreo activo.  
   Registro generado: Log del pipeline. Exigido a partir del nivel 2.
7. **Verificar el resultado.** Verificar pruebas de humo, SLOs e indicadores. Si el criterio falla, revertir.  
   Registro generado: Resultado de las pruebas de humo y de los indicadores. Exigido a partir del nivel 3.
8. **Cerrar y aprender.** Registrar el resultado en la CR. Un cambio que falló genera un post-mortem con la plantilla del Playbook; un cambio de emergencia pasa por una revisión posterior.  
   Registro generado: CR cerrada y post-mortem. Exigido a partir del nivel 3.

## 7. Criterios de salida

- CR o pull request con clase, riesgo, aprobación y resultado
- Reversión disponible y probada
- Changelog actualizado
- Post-mortem abierto para cada cambio con falla

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Todo cambio en producción pasa por control de versiones con revisión
- [ ] Registro de cada cambio con aprobación de una persona distinta del autor

### Nivel 3 · Definido

- [ ] Rollback documentado
- [ ] Changelog
- [ ] Clases de cambio (estándar, normal, de emergencia) y criterios de riesgo publicados
- [ ] Evaluación de impacto registrada en los cambios normales

### Nivel 4 · Medido

- [ ] Despliegue sin ventana de mantenimiento
- [ ] Métricas DORA monitoreadas, en especial la tasa de fallas en cambios y el tiempo de recuperación
- [ ] Cambios estándar aprobados por el pipeline cuando las verificaciones pasan

### Nivel 5 · Optimizado

- [ ] Aprobación basada en evidencia
- [ ] Releases progresivos automatizados, con reversión automática

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| CR o pull request | Descripción, motivo, clase, ítem vinculado | [sistema o carpeta] | [plazo] | [rol] |
| Evaluación de riesgo | Impactos, dependencias y ventana, cuando corresponda | [sistema o carpeta] | [plazo] | [rol] |
| Aprobación | Quién aprobó, cuándo y en qué clase | [sistema o carpeta] | [plazo] | [rol] |
| Ejecución | Log del pipeline con la versión desplegada | [sistema o carpeta] | [plazo] | [rol] |
| Verificación | Resultado de las pruebas de humo y de los indicadores después del cambio | [sistema o carpeta] | [plazo] | [rol] |
| Post-mortem | Para cambios con falla, sin atribución de culpa | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Tasa de fallas en cambios | [definir] | [mensual] | [rol] |
| Tiempo de recuperación de un despliegue fallido | [definir] | [mensual] | [rol] |
| Cambios promovidos sin aprobación manual, por clase de riesgo[1] | [definir] | [mensual] | [rol] |
| Tiempo de espera por aprobación | [definir] | [mensual] | [rol] |
| Cambios de emergencia por período | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Registrar | CR o pull request | ISO/IEC 27002 8.32 · ISO/IEC 20000-1 8.5.1 | Nivel 2 |
| 2. Clasificar | Clase registrada en la CR | ISO/IEC 20000-1 8.5.1 | Nivel 3 |
| 3. Evaluar impacto y riesgo | Evaluación de riesgo | ISO 9001 8.5.6 (control de los cambios) · ISO/IEC 27002 8.32 | Nivel 3 |
| 4. Planificar la reversión | Plan de rollback | ISO/IEC 27002 8.32 | Nivel 3 |
| 5. Aprobar | Aprobación nominal registrada | ISO 9001 8.5.6 y 8.3.6 · ISO/IEC 27002 5.3 | Nivel 2 |
| 6. Ejecutar mediante el pipeline | Log del pipeline | ISO/IEC/IEEE 12207 6.3.5 (gestión de la configuración) | Nivel 2 |
| 7. Verificar el resultado | Resultado de las pruebas de humo y de los indicadores | ISO 9001 8.5.6 | Nivel 3 |
| 8. Cerrar y aprender | CR cerrada y post-mortem | ISO 9001 10.2 (no conformidad y acción correctiva) | Nivel 3 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Solicitud de cambio (CR) · archivo `procedimentos/templates/es/change_request.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Plan de rollback · archivo `procedimentos/templates/es/plano_rollback.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Post-mortem y Registro de gate, en el Playbook

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita · Knight Capital, 2012: un despliegue incorrecto reactiva una función antigua** (C01, paso 6). Lección: Desplegar siempre por el pipeline y verificar el resultado. Eliminar el código muerto. Asignar un responsable a las alertas. Fuente: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evita → Haz · CrowdStrike, 2024: contenido de configuración sin despliegue gradual** (C02, paso 2). Lección: La configuración y el contenido son cambios: pruebas, clasificación de riesgo y ampliación gradual. Fuente: CrowdStrike, centro de remediación https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evita → Haz · Cloudflare, 2019: regla desplegada globalmente sin despliegue gradual** (C03, paso 2). Lección: Los cambios "rápidos por naturaleza" también siguen un camino gradual, con una excepción de emergencia explícita. Fuente: Cloudflare, 2 de julio de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evita → Haz · Cloudflare, 2025: un cambio de permisos genera un archivo de configuración inválido** (C04, paso 3). Lección: Un cambio de permisos o de datos es un cambio de producción. Los artefactos generados automáticamente necesitan validación antes de propagarse. Fuente: Cloudflare, 18 de noviembre de 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Evita → Haz · AWS S3, 2017: comando operativo con una entrada incorrecta** (C06, pasos 1, 2, 3). Lección: La operación manual en producción es un cambio. Las herramientas operativas necesitan límites. El monitoreo no puede depender de lo que monitorea. Fuente: AWS, S3 en 2017 https://aws.amazon.com/message/41926/
- **Evita → Haz · AWS DynamoDB, 2025: condición de carrera en la automatización de DNS** (C07, paso 3). Lección: La automatización también necesita límites de actuación y pruebas de falla. Fuente: AWS, DynamoDB en 2025 https://aws.amazon.com/message/101925/
- **Evita → Haz · Facebook, 2021: una herramienta de auditoría con un defecto deja pasar un comando global** (C08, paso 5). Lección: Los controles automáticos de aprobación también necesitan pruebas. Ejercicios de recuperación a escala. Fuente: Meta, 4 de octubre de 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Evita → Haz · Roblox, 2021: 73 horas fuera de servicio y telemetría dependiente del sistema que cayó** (C09, pasos 2, 3). Lección: La observabilidad debe sobrevivir a la falla de lo que observa. Fuente: Roblox, restablecimiento del servicio https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Evita → Haz · GitLab.com, 2017: backups que no se restauraban** (C12, paso 8). Lección: Un backup solo tiene valor con una restauración probada y un responsable. Fuente: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Evita → Haz · Atlassian, 2022: script de eliminación con identificadores equivocados** (C13, pasos 3, 4). Lección: La revisión abarca la intención y los datos de entrada. Las operaciones destructivas deben tener eliminación reversible y ensayo de recuperación. Fuente: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evita → Haz · Replit, 2025: un agente borra la base de datos de producción durante un congelamiento** (C27, paso 5). Lección: Un congelamiento declarado por escrito no reemplaza un bloqueo técnico. Entornos separados y agente sin credencial de producción. Fuente: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Haz · Google SRE: cultura de post-mortem sin culpa** (C42, paso 8). Fuente: Google SRE, cultura de post-mortem https://sre.google/sre-book/postmortem-culture/
- **Evita → Haz · Amber Electric, 2021: un defecto en una rutina de datos multiplica la factura de DynamoDB** (C50, pasos 3, 7, 8). Lección: Haga seguimiento del costo de cada servicio junto con las métricas de uso y verifique ambos después de cada cambio. Fuente: Amber, It all started with a very large AWS bill https://www.amber.com.au/blog/amber-engineering-blog-it-all-started-with-a-very-large-aws-bill
- **Evita · Ministerio de Salud de Brasil, 2022: vulnerabilidad en un sistema de registro y aviso tardío a los titulares** (C54, paso 8). Lección: Pruebe el control de acceso de todo sistema con datos personales antes de publicarlo y mantenga un procedimiento de respuesta que comunique a los titulares dentro del plazo y con el contenido exigidos. Fuente: ANPD, Circuito Deliberativo 37/2025: Voto nº 47/2025/DIR-IM/CD (versión pública) https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2025/cd-37-2025-votos.pdf
- **Haz · ANPD, 2024: reglamento de comunicación y registro de incidentes de seguridad** (C56, pasos 1, 8). Lección: Mantenga un registro de incidentes con los campos mínimos del reglamento y un procedimiento de comunicación que se cumpla en tres días hábiles. Fuente: Ministerio de Justicia de Brasil, Biblioteca Digital: Resolución CD/ANPD nº 15/2024 (texto completo) https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html
- **Haz · Terraform: plan antes del apply y bloqueo del estado** (C64, pasos 3, 6). Lección: Al aprovisionar mediante código (POP-01, paso 4), genere y guarde el plan, adjúntelo a la evaluación de impacto (POP-03, paso 3) y aplique ese mismo archivo por el pipeline, en un backend con bloqueo de estado activo. Fuente: HashiCorp, documentación de Terraform: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan
- **Haz · Azure DevOps: políticas de branch en el pull request** (C65, paso 1). Lección: Configure en el branch principal un mínimo de revisores sin autoaprobación, el restablecimiento de los votos en cada push, un build de validación obligatorio y un ítem de trabajo vinculado, para que la revisión (POP-02, pasos 5 y 6) y el registro del cambio (POP-03, paso 1) se exijan antes de integrar. Fuente: Microsoft Learn, documentación de Azure DevOps: Set and manage branch policies https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[7]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[8], el CMMI[9] y el MPS.BR[10], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO/IEC 27002:2022, control 8.32[2]; ISO 9001:2026, cláusulas 8.3.6 y 8.5.6[3]; ISO/IEC 20000-1:2018, cláusula 8.5.1[4]; ISO/IEC/IEEE 12207:2026, proceso 6.3.5[5]. Los cambios en el propio sistema de gestión siguen la cláusula 6.3 de la ISO/IEC 27001:2022 y de la ISO 9001:2026[6].

1. DORA. Streamlining change approval. https://dora.dev/capabilities/streamlining-change-approval/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
6. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
7. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
8. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
9. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
10. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-03 · Gestión de cambios · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-mudancas
