---
documento: VDSE-POP-05
titulo: "Release y reversión"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-release
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-05 · Release y reversión
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-05 · Release y reversión

Procedimiento Operativo Estándar del VDSE · Dimensión 08 · Integración, entrega y release

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-05 (sustitúyalo por el código de su organización) |
| Título | Release y reversión |
| Proceso en la escala VDSE | Dimensión 08 · Integración, entrega y release |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Liberar versiones de forma controlada, comunicada y reversible, separando el despliegue del código de la liberación de la funcionalidad al usuario.

## 2. Alcance

Releases de productos, APIs publicadas y cambios de configuración con efecto para el usuario.

## 3. Términos y definiciones

- **API.** Application Programming Interface. Contrato mediante el cual los sistemas intercambian datos y funciones.
- **Definition of Done.** Estado en que el trabajo cumple las medidas de calidad exigidas para considerarse concluido y someterse al gate.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Responsable del release en el equipo | [nombre y cargo] |
| Aprueba | Product owner y tech lead | [nombre y cargo] |
| Audita | Calidad | [nombre y cargo] |

## 5. Entradas

- Versión candidata aprobada en el pipeline
- Changelog
- Plan de rollback
- Criterios de liberación y de reversión

## 6. Procedimiento

1. **Definir la versión y el contenido.** Asignar la versión semántica y actualizar el changelog.  
   Registro generado: Changelog. Exigido a partir del nivel 2.
2. **Confirmar la liberación.** Verificar los quality gates, Definition of Done y el registro de gate.  
   Registro generado: Registro de gate y Definition of Done. Exigido a partir del nivel 3.
3. **Preparar la reversión.** Revisar el plan de rollback y el criterio objetivo de reversión, por ejemplo, errores por encima del SLO.  
   Registro generado: Plan de rollback. Exigido a partir del nivel 3.
4. **Desplegar sin exponer.** Desplegar con las feature flags desactivadas[1] o en canary para una pequeña parte de los usuarios[2].  
   Registro generado: Registro del canary o de las flags. Exigido a partir del nivel 4.
5. **Ampliar.** Aumentar la exposición de forma gradual mientras los indicadores se mantienen dentro de lo esperado.  
   Registro generado: Registro de exposición e indicadores. Exigido a partir del nivel 4.
6. **Revertir si es necesario.** Desactivar la flag o volver a la versión anterior en cuanto se alcance el criterio de reversión, y registrar el motivo.  
   Registro generado: Registro de reversión. Exigido a partir del nivel 3.
7. **Comunicar.** Publicar las notas de versión para los usuarios y las áreas interesadas.  
   Registro generado: Notas de versión publicadas. Exigido a partir del nivel 3.
8. **Limpiar.** Eliminar las flags de release que ya cumplieron su función.  
   Registro generado: Inventario de flags actualizado. Exigido a partir del nivel 4.

## 7. Criterios de salida

- Versión y changelog publicados
- Exposición completa o reversión registrada
- Flags de release antiguas eliminadas

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Versionado semántico
- [ ] Build automatizado
- [ ] Registro de la versión desplegada en cada ambiente

### Nivel 3 · Definido

- [ ] Changelog
- [ ] Rollback documentado
- [ ] Rollback ensayado en staging

### Nivel 4 · Medido

- [ ] Feature flags y canary
- [ ] Despliegue sin ventana de mantenimiento
- [ ] Criterios de reversión monitoreados durante la ampliación

### Nivel 5 · Optimizado

- [ ] Releases progresivos automatizados
- [ ] Ampliación y reversión automáticas basadas en evidencia

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| Changelog y notas de versión | Qué cambió en cada versión | [sistema o carpeta] | [plazo] | [rol] |
| Plan de rollback | Pasos, responsable y criterio de reversión | [sistema o carpeta] | [plazo] | [rol] |
| Registro de exposición | Porcentaje de usuarios por etapa e indicadores observados | [sistema o carpeta] | [plazo] | [rol] |
| Registro de reversión | Motivo, horario y versión restaurada | [sistema o carpeta] | [plazo] | [rol] |
| Inventario de flags | Flags activas, finalidad, responsable y fecha prevista de eliminación | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Releases revertidos por período | [definir] | [mensual] | [rol] |
| Tiempo de recuperación después de la reversión | [definir] | [mensual] | [rol] |
| Antigüedad media de las flags de release | [definir] | [mensual] | [rol] |
| Tasa de fallas en cambios | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Definir la versión y el contenido | Changelog | ISO/IEC/IEEE 12207 6.3.5 (gestión de la configuración) | Nivel 2 |
| 2. Confirmar la liberación | Registro de gate y Definition of Done | ISO 9001 8.6 (liberación de los productos y servicios) | Nivel 3 |
| 3. Preparar la reversión | Plan de rollback | ISO/IEC 27002 8.32 | Nivel 3 |
| 4. Desplegar sin exponer | Registro del canary o de las flags | ISO/IEC 20000-1 8.5.3 (gestión de releases y despliegue) | Nivel 4 |
| 5. Ampliar | Registro de exposición e indicadores | ISO/IEC/IEEE 12207 6.4.10 (transición) | Nivel 4 |
| 6. Revertir si es necesario | Registro de reversión | ISO 9001 8.7 (control de las salidas no conformes) | Nivel 3 |
| 7. Comunicar | Notas de versión publicadas | ISO/IEC 20000-1 8.5.3 | Nivel 3 |
| 8. Limpiar | Inventario de flags actualizado | ISO/IEC 27002 8.9 (gestión de la configuración) | Nivel 4 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Plan de rollback · archivo `procedimentos/templates/es/plano_rollback.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Definition of Done por nivel · archivo `procedimentos/templates/es/definition_of_done_por_nivel.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita · Knight Capital, 2012: un despliegue incorrecto reactiva una función antigua** (C01, pasos 4, 6). Lección: Desplegar siempre por el pipeline y verificar el resultado. Eliminar el código muerto. Asignar un responsable a las alertas. Fuente: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evita → Haz · CrowdStrike, 2024: contenido de configuración sin despliegue gradual** (C02, paso 5). Lección: La configuración y el contenido son cambios: pruebas, clasificación de riesgo y ampliación gradual. Fuente: CrowdStrike, centro de remediación https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evita → Haz · Cloudflare, 2019: regla desplegada globalmente sin despliegue gradual** (C03, pasos 5, 6). Lección: Los cambios "rápidos por naturaleza" también siguen un camino gradual, con una excepción de emergencia explícita. Fuente: Cloudflare, 2 de julio de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evita → Haz · Google Cloud, 2025: código nuevo sin feature flag y sin manejo de errores** (C05, paso 4). Lección: Desplegar sin exponer y activar mediante flag. Validar los datos replicados globalmente. Fuente: Google Cloud, incidente del 12 de junio de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evita → Haz · Roblox, 2021: 73 horas fuera de servicio y telemetría dependiente del sistema que cayó** (C09, paso 4). Lección: La observabilidad debe sobrevivir a la falla de lo que observa. Fuente: Roblox, restablecimiento del servicio https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Evita · TSB, 2018: migración de una sola vez** (C10, pasos 2, 5). Lección: Criterio de preparación verificable, ampliación gradual y supervisión de terceros. Fuente: TSB, publicación de la revisión https://www.tsb.co.uk/news-releases/slaughter-and-may.html
- **Haz · Amazon: despliegues seguros sin intervención manual** (C39, pasos 4, 5, 6). Fuente: AWS Builder Center, despliegues seguros https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Haz · Google y Netflix: análisis automatizado de canary (Kayenta)** (C40, pasos 5, 6). Fuente: Google Cloud, Kayenta https://cloud.google.com/blog/products/gcp/introducing-kayenta-an-open-automated-canary-analysis-tool-from-google-and-netflix
- **Evita · Rite Aid, 2021: agendamiento de vacunas inaccesible para lectores de pantalla y teclado** (C57, paso 2). Lección: Incorpore la verificación de accesibilidad al pipeline y bloquee la publicación de un flujo crítico con una barrera conocida. Fuente: DOJ, acuerdo con Rite Aid en el marco de la ADA (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Evita → Haz · Banco Central de Brasil, 2025: el MED 2.0 rastrea los fondos más allá de la primera cuenta** (C60, paso 5). Lección: Mida la efectividad de cada mecanismo en producción y ajuste el diseño cuando los datos muestren dónde deja de alcanzar el problema. Fuente: Banco Central de Brasil, Voto 105/2025-BCB (MED y claves Pix) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf
- **Haz · Vercel: despliegue de vista previa e Instant Rollback** (C62, pasos 3, 4, 6). Lección: Antes de desplegar (POP-05, paso 4), verifique la versión en una vista previa o en un despliegue de producción aún no promovido y deje identificado el despliegue anterior al que Instant Rollback volverá en el paso 6. Fuente: Vercel, documentación: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback
- **Haz · Netlify: Deploy Previews, reversión y despliegue bloqueado** (C63, pasos 4, 6). Lección: Revise el cambio en el Deploy Preview del pull request (POP-02, paso 5) y, después de una reversión en producción (POP-05, paso 6), bloquee el despliegue publicado para que el próximo push con publicación automática no sobrescriba la versión restaurada. Fuente: Netlify, documentación: Deploy Previews https://docs.netlify.com/deploy/deploy-types/deploy-previews/

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[7]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[8], el CMMI[9] y el MPS.BR[10], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO 9001:2026, cláusula 8.6[3]; ISO/IEC 20000-1:2018, cláusula 8.5.3[4]; ISO/IEC 27002:2022, control 8.32[5]; ISO/IEC/IEEE 12207:2026, proceso 6.4.10[6].

1. Pete Hodgson. Feature Toggles (aka Feature Flags). https://martinfowler.com/articles/feature-toggles.html
2. Danilo Sato. Canary Release. https://martinfowler.com/bliki/CanaryRelease.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
6. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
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

VDSE-POP-05 · Release y reversión · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-release
