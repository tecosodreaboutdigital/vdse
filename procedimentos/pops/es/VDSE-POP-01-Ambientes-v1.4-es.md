---
documento: VDSE-POP-01
titulo: "Ambientes"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-ambientes
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-01 · Ambientes
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-01 · Ambientes

Procedimiento Operativo Estándar del VDSE · Dimensión 07 · Ambientes y hosting

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-01 (sustitúyalo por el código de su organización) |
| Título | Ambientes |
| Proceso en la escala VDSE | Dimensión 07 · Ambientes y hosting |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Mantener los ambientes de desarrollo, staging y producción separados, reproducibles y con datos adecuados a la finalidad de cada uno, para que todo cambio se pruebe sin exponer a clientes ni datos reales.

## 2. Alcance

Todos los ambientes que ejecutan código del producto, incluidos los ambientes efímeros y los sandboxes de agentes, en infraestructura propia o en la nube.

## 3. Términos y definiciones

- **Acción correctiva.** Acción que elimina la causa de una no conformidad para evitar que se repita, con responsable, plazo y verificación de eficacia.
- **Ambiente efímero.** Ambiente completo creado automáticamente para cada pull request y destruido después de la revisión.
- **Auditoría interna.** Evaluación sistemática realizada por la propia organización, o en su nombre, para verificar si el sistema de gestión cumple los requisitos.
- **Infraestructura como código.** Ambientes y servidores descritos en archivos versionados y creados automáticamente, en lugar de configurados a mano.
- **ISO/IEC.** Normas internacionales publicadas por ISO e IEC, como las series 27000, de seguridad de la información, y 25000, de calidad de software.
- **No conformidad.** Incumplimiento de un requisito de norma, contrato o procedimiento interno, identificado en una auditoría o en la operación.
- **POP.** Procedimiento Operativo Estándar. Documento que describe el objetivo, el alcance, los roles, los pasos, los registros y los criterios de un proceso que se repite.
- **Pull request.** Solicitud de integración de un cambio al código principal, revisada antes del merge.
- **RPO y RTO.** RPO: cuántos datos se pueden perder en un desastre. RTO: en cuánto tiempo debe volver el servicio.
- **Segregación de funciones.** Separación entre quien ejecuta y quien aprueba una actividad, para reducir errores y fraudes.
- **Staging.** Ambiente lo más parecido posible a producción, usado para validar la versión candidata.
- **Twelve-Factor.** Doce principios para aplicaciones en la nube, como la configuración por variables de entorno y la paridad entre ambientes.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Ingeniería de plataforma o el propio equipo de producto | [nombre y cargo] |
| Aprueba | Tech lead y responsable de seguridad de la información | [nombre y cargo] |
| Audita | Calidad o auditoría interna | [nombre y cargo] |

## 5. Entradas

- Inventario de ambientes
- Política de acceso por rol
- Clasificación de datos de la dimensión 06 de la escala
- Metas de RPO y RTO, en los servicios críticos

## 6. Procedimiento

1. **Inventariar.** Registrar cada ambiente con su finalidad, su responsable, quién accede y qué tipo de datos contiene.  
   Registro generado: Inventario de ambientes. Exigido a partir del nivel 2.
2. **Separar y restringir.** Mantener producción con acceso mínimo, nominal y registrado. La escritura en producción fuera del pipeline exige un registro de excepción.  
   Registro generado: Revisión de accesos. Exigido a partir del nivel 2.
3. **Configurar por variables.** Mantener la configuración en variables de entorno y los secretos en una bóveda de secretos, nunca en el código[1].  
   Registro generado: Definición de variables y bóveda de secretos. Exigido a partir del nivel 2.
4. **Aprovisionar por código.** Crear los ambientes a partir de definiciones versionadas y revisadas en pull request, como cualquier otro cambio.  
   Registro generado: Historial de las definiciones de infraestructura. Exigido a partir del nivel 3.
5. **Preparar datos de prueba.** Usar datos sintéticos o anonimizados. Usar datos de producción fuera de producción exige aprobación registrada y enmascaramiento.  
   Registro generado: Aprobación y evidencia de enmascaramiento. Exigido a partir del nivel 3.
6. **Verificar la paridad.** Comparar las versiones de runtime, configuración y dependencias entre staging y producción antes de los releases relevantes.  
   Registro generado: Informe de paridad. Exigido a partir del nivel 4.
7. **Probar la recuperación.** Restaurar backups y medir el tiempo de recuperación frente a las metas de RPO y RTO.  
   Registro generado: Informe de prueba de restauración. Exigido a partir del nivel 4.
8. **Revisar y corregir.** Verificar el inventario, los accesos y las divergencias en el período definido y abrir una acción correctiva para cada desvío.  
   Registro generado: Acción correctiva registrada. Exigido a partir del nivel 2.

## 7. Criterios de salida

- Inventario actualizado y con responsable por ambiente
- Revisión de accesos registrada en el período
- Ninguna divergencia de paridad sin registro
- Prueba de restauración dentro de las metas, a partir del nivel 4

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Desarrollo, staging y producción separados
- [ ] Configuración por variables de entorno
- [ ] Acceso a producción por rol, nominal y registrado
- [ ] Inventario de ambientes con responsable

### Nivel 3 · Definido

- [ ] Infraestructura como código, revisada en pull request
- [ ] Ambientes reproducibles
- [ ] Datos de staging anonimizados
- [ ] Principios Twelve-Factor

### Nivel 4 · Medido

- [ ] Ambientes efímeros por pull request
- [ ] Paridad entre staging y producción verificada
- [ ] Backups probados con RPO y RTO definidos
- [ ] Plan de continuidad alineado con la ISO 22301 en los servicios críticos

### Nivel 5 · Optimizado

- [ ] Plataforma interna de autoservicio
- [ ] Redundancia por zonas o regiones según la criticidad
- [ ] Sandbox aislado para agentes, con permisos y registros propios

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| Inventario de ambientes | Lista fechada con finalidad, responsable, acceso y clase de datos | [sistema o carpeta] | [plazo] | [rol] |
| Definiciones de infraestructura | Historial del repositorio con revisión en pull request | [sistema o carpeta] | [plazo] | [rol] |
| Revisión de accesos | Registro periódico de quién tiene acceso y de las bajas realizadas | [sistema o carpeta] | [plazo] | [rol] |
| Uso de datos de producción | Aprobación registrada y evidencia de enmascaramiento | [sistema o carpeta] | [plazo] | [rol] |
| Informe de paridad | Comparación entre staging y producción por release relevante | [sistema o carpeta] | [plazo] | [rol] |
| Prueba de restauración | Fecha, tiempo medido y comparación con RPO y RTO | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Escrituras en producción fuera del pipeline | cero | [mensual] | [rol] |
| Divergencias de paridad por release | [definir] | [mensual] | [rol] |
| Tiempo para crear un ambiente completo | [definir] | [mensual] | [rol] |
| Resultado de la última prueba de restauración frente a RPO y RTO | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Inventariar | Inventario de ambientes | ISO/IEC 27002 8.9 (gestión de la configuración) · ISO 9001 7.5 (información documentada) | Nivel 2 |
| 2. Separar y restringir | Revisión de accesos | ISO/IEC 27002 5.3 (segregación de funciones) y 8.31 (separación de ambientes) | Nivel 2 |
| 3. Configurar por variables | Definición de variables y bóveda de secretos | ISO/IEC 27002 8.9 | Nivel 2 |
| 4. Aprovisionar por código | Historial de las definiciones de infraestructura | ISO/IEC 27002 8.9 y 8.32 (gestión de cambios) | Nivel 3 |
| 5. Preparar datos de prueba | Aprobación y evidencia de enmascaramiento | ISO/IEC 27002 8.33 (información de prueba) | Nivel 3 |
| 6. Verificar la paridad | Informe de paridad | ISO/IEC 27002 8.31 | Nivel 4 |
| 7. Probar la recuperación | Informe de prueba de restauración | ISO/IEC 27002 8.13 (copias de seguridad) · ISO 22301 · ISO/IEC 20000-1 8.7.2 | Nivel 4 |
| 8. Revisar y corregir | Acción correctiva registrada | ISO 9001 10.2 (no conformidad y acción correctiva) | Nivel 2 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Inventario de ambientes · archivo `procedimentos/templates/es/inventario_ambientes.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Plantilla de POP · archivo `procedimentos/templates/es/modelo_pop.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Ambientes y hosting, en la escala

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita → Haz · AWS S3, 2017: comando operativo con una entrada incorrecta** (C06, paso 2). Lección: La operación manual en producción es un cambio. Las herramientas operativas necesitan límites. El monitoreo no puede depender de lo que monitorea. Fuente: AWS, S3 en 2017 https://aws.amazon.com/message/41926/
- **Evita → Haz · Facebook, 2021: una herramienta de auditoría con un defecto deja pasar un comando global** (C08, paso 7). Lección: Los controles automáticos de aprobación también necesitan pruebas. Ejercicios de recuperación a escala. Fuente: Meta, 4 de octubre de 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Evita → Haz · GitLab.com, 2017: backups que no se restauraban** (C12, pasos 2, 7). Lección: Un backup solo tiene valor con una restauración probada y un responsable. Fuente: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Evita → Haz · Atlassian, 2022: script de eliminación con identificadores equivocados** (C13, paso 7). Lección: La revisión abarca la intención y los datos de entrada. Las operaciones destructivas deben tener eliminación reversible y ensayo de recuperación. Fuente: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evita · Tea (aplicación), 2025: almacenamiento heredado olvidado y expuesto** (C14, pasos 1, 8). Lección: El inventario incluye los almacenamientos antiguos. Los datos sin finalidad deben eliminarse, conforme a la política de retención y a la LGPD. Fuente: Tea, comunicado reproducido https://simonwillison.net/2025/Jul/26/official-statement-from-tea/
- **Evita · Uber, 2014 y 2016: clave de nube con privilegio total en un repositorio de código** (C15, pasos 2, 3). Lección: Secretos fuera del código, mínimo privilegio, MFA y escaneo de secretos en el pipeline. Fuente: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Evita · Toyota T-Connect, 2022: clave de acceso en un repositorio público durante casi cinco años** (C16, paso 3). Lección: Las reglas sobre secretos se aplican a terceros. Escaneo continuo y rotación de claves. Fuente: Toyota, comunicado oficial https://global.toyota/jp/newsroom/corporate/38095972.html
- **Evita · Equifax, 2017: corrección crítica no aplicada** (C17, paso 1). Lección: Inventario de dependencias, plazo de corrección e inventario de certificados. Fuente: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Evita → Haz · CircleCI, 2023: la sesión robada de un ingeniero da acceso a producción** (C18, paso 2). Lección: Acceso a producción mínimo y auditado. Los secretos en CI concentran riesgo y exigen rotación. Fuente: CircleCI, informe del incidente https://circleci.com/blog/jan-4-2023-incident-report/
- **Evita → Haz · Replit, 2025: un agente borra la base de datos de producción durante un congelamiento** (C27, paso 2). Lección: Un congelamiento declarado por escrito no reemplaza un bloqueo técnico. Entornos separados y agente sin credencial de producción. Fuente: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Evita → Haz · Supabase MCP, 2025: un agente con clave privilegiada lee datos no confiables** (C30, paso 2). Lección: Un agente nunca recibe una credencial privilegiada de producción. Fuente: General Analysis, Supabase MCP https://generalanalysis.com/blog/supabase-mcp-blog
- **Evita · Iamspe, 2022: sistema accesible sin credenciales y sin registros de acceso** (C55, paso 2). Lección: Exija autenticación en toda ruta que exponga datos personales y conserve registros de acceso desde la primera versión, para poder medir el alcance de un incidente. Fuente: ANPD, expediente público del proceso sancionador nº 00261.001969/2022-41 (Iamspe) https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao/saiba-como_fiscalizamos/arquivos/iamspe-00261-0019692022-41.pdf
- **Haz · Terraform: plan antes del apply y bloqueo del estado** (C64, paso 4). Lección: Al aprovisionar mediante código (POP-01, paso 4), genere y guarde el plan, adjúntelo a la evaluación de impacto (POP-03, paso 3) y aplique ese mismo archivo por el pipeline, en un backend con bloqueo de estado activo. Fuente: HashiCorp, documentación de Terraform: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[6]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[7], el CMMI[8] y el MPS.BR[9], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO/IEC 27002:2022, controles 5.3, 8.9, 8.13, 8.31 y 8.33[2]; ISO/IEC 27001:2022, anexo A[3]; ISO 22301:2019, en los servicios críticos[4]; ISO/IEC 20000-1:2018, cláusula 8.7.2[5].

1. 12factor.net. The Twelve-Factor App. https://12factor.net/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
4. ISO. ISO 22301:2019, Business continuity management systems. https://www.iso.org/standard/75106.html
5. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
6. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
7. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
8. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
9. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-01 · Ambientes · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-ambientes
