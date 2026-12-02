---
documento: VDSE-POP-02
titulo: "Codificación y revisión"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-codificacao
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-02 · Codificación y revisión
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-02 · Codificación y revisión

Procedimiento Operativo Estándar del VDSE · Dimensión 08 · Integración, entrega y release

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-02 (sustitúyalo por el código de su organización) |
| Título | Codificación y revisión |
| Proceso en la escala VDSE | Dimensión 08 · Integración, entrega y release |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Garantizar que todo código integrado en la rama principal siga los estándares del equipo y haya sido revisado por una persona distinta del autor, con la revisión registrada en la plataforma de desarrollo.

## 2. Alcance

Código de producto, infraestructura como código, definiciones de pipeline y cambios producidos por agentes de código.

## 3. Términos y definiciones

- **Agente de IA.** Sistema basado en un modelo de lenguaje que planifica y ejecuta acciones con herramientas para alcanzar un objetivo, dentro de límites definidos.
- **Backlog.** Lista priorizada del trabajo por hacer. En el VDSE, cada ítem debe estar vinculado a una hipótesis de valor.
- **CR.** Change request, o solicitud de cambio: registro formal de un cambio propuesto, con motivo, impacto, riesgo, plan de reversión y aprobación.
- **Evals.** Pruebas para sistemas de IA: una entrada, una lógica de evaluación y una medida de éxito, ejecutadas de forma repetible.
- **Prueba de mutación.** Técnica que altera el código a propósito y verifica si la suite de pruebas lo detecta. Mide la eficacia de las pruebas, no solo la cobertura.
- **Spec.** Especificación del comportamiento esperado de una funcionalidad, con criterios de aceptación. En el VDSE, también es contexto para agentes.
- **Trunk-based development.** Práctica de integrar cambios pequeños y frecuentes en una única rama principal.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Autor del cambio, persona o agente bajo supervisión | [nombre y cargo] |
| Aprueba | Revisor designado, distinto del autor; responsables del código en las áreas críticas | [nombre y cargo] |
| Audita | Calidad | [nombre y cargo] |

## 5. Entradas

- Guía de codificación del equipo
- Checklist de revisión
- Spec con criterios de aceptación
- Reglas de análisis estático

## 6. Procedimiento

1. **Abrir una rama corta.** Crear una rama de vida corta a partir de la rama principal, vinculada a un ítem de backlog o a una CR[1].  
   Registro generado: Rama vinculada a un ítem o CR. Exigido a partir del nivel 3.
2. **Implementar.** Seguir la guía de codificación y las reglas de codificación segura. Los agentes de código reciben la guía y la spec como contexto.  
   Registro generado: Commits atribuidos al autor. Exigido a partir del nivel 2.
3. **Verificar antes de la solicitud.** Ejecutar lint, pruebas unitarias, análisis estático y escaneo de secretos.  
   Registro generado: Informes de lint, pruebas y análisis estático. Exigido a partir del nivel 3.
4. **Abrir el pull request.** Usar la plantilla del VDSE: objetivo, ítem vinculado, clase del cambio, riesgos, pruebas y evidencias[2].  
   Registro generado: Pull request completado según la plantilla. Exigido a partir del nivel 3.
5. **Revisar.** El revisor aplica el checklist y registra los comentarios y la aprobación en la plataforma[3]. El código producido por agentes tiene revisión humana obligatoria.  
   Registro generado: Comentarios y aprobación en la plataforma. Exigido a partir del nivel 2.
6. **Resolver y aprobar.** El autor responde a los comentarios. La protección de rama impide el merge sin aprobación y sin verificaciones en verde.  
   Registro generado: Configuración de protección de rama. Exigido a partir del nivel 3.
7. **Integrar.** Hacer el merge en la rama principal y eliminar la rama.  
   Registro generado: Merge registrado en la rama principal. Exigido a partir del nivel 2.

## 7. Criterios de salida

- Aprobación registrada por una persona distinta del autor
- Verificaciones obligatorias en verde
- Ítem de backlog o CR vinculado
- Rama eliminada después del merge

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Control de versiones con revisión de código
- [ ] Guía de revisión escrita
- [ ] Secretos fuera del código
- [ ] Aprobación de una persona distinta del autor antes del merge

### Nivel 3 · Definido

- [ ] Trunk-based development, con ramas de vida corta
- [ ] Análisis estático en el pipeline, con reglas que cubren la CWE Top 25
- [ ] Revisión humana obligatoria para el código de agentes
- [ ] Plantilla estándar de pull request de la organización y protección de rama

### Nivel 4 · Medido

- [ ] Medidas de calidad de código según la ISO/IEC 5055
- [ ] Pruebas de mutación en los módulos críticos
- [ ] Tiempo de revisión y tamaño de pull request monitoreados

### Nivel 5 · Optimizado

- [ ] Pruebas y evals mantenidas con apoyo de agentes, bajo revisión
- [ ] Reglas de la guía de codificación verificadas automáticamente en el pipeline

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| Historial de commits | Autor, fecha y mensaje de cada cambio | [sistema o carpeta] | [plazo] | [rol] |
| Pull request | Descripción según la plantilla, comentarios, aprobación y verificaciones | [sistema o carpeta] | [plazo] | [rol] |
| Protección de rama | Configuración que exige aprobación y verificaciones antes del merge | [sistema o carpeta] | [plazo] | [rol] |
| Informe de análisis estático | Alertas encontradas y tratamiento aplicado | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Pull requests con aprobación de un tercero | 100% | [mensual] | [rol] |
| Tiempo hasta la primera revisión | [definir] | [mensual] | [rol] |
| Tamaño medio del pull request | [definir] | [mensual] | [rol] |
| Defectos encontrados en la revisión comparados con los que llegaron a producción | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Abrir una rama corta | Rama vinculada a un ítem o CR | ISO/IEC/IEEE 12207 6.3.5 (gestión de la configuración) | Nivel 3 |
| 2. Implementar | Commits atribuidos al autor | ISO/IEC 27002 8.28 (codificación segura) y 8.4 (acceso al código fuente) | Nivel 2 |
| 3. Verificar antes de la solicitud | Informes de lint, pruebas y análisis estático | ISO/IEC 27002 8.28 · ISO/IEC/IEEE 12207 6.4.9 (verificación) | Nivel 3 |
| 4. Abrir el pull request | Pull request completado según la plantilla | ISO 9001 7.5 (información documentada) | Nivel 3 |
| 5. Revisar | Comentarios y aprobación en la plataforma | ISO/IEC 27002 5.3 (segregación de funciones) · ISO 9001 8.3.4 (controles del diseño y desarrollo) | Nivel 2 |
| 6. Resolver y aprobar | Configuración de protección de rama | ISO/IEC 27002 8.4 y 8.32 | Nivel 3 |
| 7. Integrar | Merge registrado en la rama principal | ISO/IEC/IEEE 12207 6.4.7 (implementación) | Nivel 2 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Plantilla de pull request · archivo `procedimentos/templates/es/pull_request_template.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Checklist de revisión de código · archivo `procedimentos/templates/es/checklist_revisao.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Definition of Done por nivel · archivo `procedimentos/templates/es/definition_of_done_por_nivel.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Spec y ADR, en el Playbook

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita · Knight Capital, 2012: un despliegue incorrecto reactiva una función antigua** (C01, paso 5). Lección: Desplegar siempre por el pipeline y verificar el resultado. Eliminar el código muerto. Asignar un responsable a las alertas. Fuente: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evita → Haz · Google Cloud, 2025: código nuevo sin feature flag y sin manejo de errores** (C05, paso 5). Lección: Desplegar sin exponer y activar mediante flag. Validar los datos replicados globalmente. Fuente: Google Cloud, incidente del 12 de junio de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evita → Haz · Atlassian, 2022: script de eliminación con identificadores equivocados** (C13, paso 5). Lección: La revisión abarca la intención y los datos de entrada. Las operaciones destructivas deben tener eliminación reversible y ensayo de recuperación. Fuente: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evita → Haz · Extensión Amazon Q para VS Code, 2025: código malicioso en una versión oficial** (C26, pasos 5, 6). Lección: Tokens de CI con alcance mínimo. Confirmación humana para las acciones de riesgo de los agentes. Fuente: AWS, boletín AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Evita · Gemini CLI, 2025: el agente no verifica el resultado de su propio comando** (C28, paso 3). Lección: El agente verifica cada paso (lectura después de la escritura), crea puntos de retorno y opera en un área aislada. Fuente: Gemini CLI, relato del usuario https://github.com/google-gemini/gemini-cli/issues/4586
- **Evita · Lovable, 2025: RLS insuficiente en aplicaciones generadas (CVE-2025-48757)** (C29, paso 5). Lección: El código generado pasa por los mismos gates. En el checklist de revisión: RLS activa, políticas restrictivas y ninguna clave privilegiada en el cliente. Fuente: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Evita · Veracode, 2025: seguridad del código generado por IA** (C31, paso 5). Lección: SAST y revisión humana obligatorios para el código generado. Fuente: Veracode, informe de 2025 https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Evita · Perry et al., 2023: asistentes de IA y exceso de confianza** (C32, paso 5). Lección: La sensación de seguridad no sirve como evidencia. Fuente: Perry et al., CCS 2023 https://arxiv.org/abs/2211.03622
- **Haz · Google: revisión de código moderna** (C41, pasos 1, 4, 5). Fuente: Google Research, revisión de código https://research.google/pubs/modern-code-review-a-case-study-at-google/
- **Haz · Google: verificación de procedencia en el despliegue (Binary Authorization for Borg)** (C43, paso 6). Fuente: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg
- **Haz · DORA, 2016 y 2017: desarrollo basado en trunk y branches de vida corta** (C52, pasos 1, 7). Lección: Mantenga pocos branches activos e integre al trunk al menos una vez al día. Fuente: DORA, Capabilities: Trunk-based development https://dora.dev/capabilities/trunk-based-development/
- **Haz · Vincent Driessen, 2020: el autor de git-flow recomienda un flujo más simple para la entrega continua** (C53, pasos 1, 7). Lección: Elija el modelo de branches según el tipo de entrega del producto y registre esa decisión. Fuente: Vincent Driessen, A successful Git branching model (nota de reflexión de 2020) https://nvie.com/posts/a-successful-git-branching-model/
- **Evita · Ministerio de Salud de Brasil, 2022: vulnerabilidad en un sistema de registro y aviso tardío a los titulares** (C54, pasos 3, 5). Lección: Pruebe el control de acceso de todo sistema con datos personales antes de publicarlo y mantenga un procedimiento de respuesta que comunique a los titulares dentro del plazo y con el contenido exigidos. Fuente: ANPD, Circuito Deliberativo 37/2025: Voto nº 47/2025/DIR-IM/CD (versión pública) https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2025/cd-37-2025-votos.pdf
- **Evita · Iamspe, 2022: sistema accesible sin credenciales y sin registros de acceso** (C55, pasos 3, 5). Lección: Exija autenticación en toda ruta que exponga datos personales y conserve registros de acceso desde la primera versión, para poder medir el alcance de un incidente. Fuente: ANPD, expediente público del proceso sancionador nº 00261.001969/2022-41 (Iamspe) https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao/saiba-como_fiscalizamos/arquivos/iamspe-00261-0019692022-41.pdf
- **Haz · Netlify: Deploy Previews, reversión y despliegue bloqueado** (C63, paso 5). Lección: Revise el cambio en el Deploy Preview del pull request (POP-02, paso 5) y, después de una reversión en producción (POP-05, paso 6), bloquee el despliegue publicado para que el próximo push con publicación automática no sobrescriba la versión restaurada. Fuente: Netlify, documentación: Deploy Previews https://docs.netlify.com/deploy/deploy-types/deploy-previews/
- **Haz · Azure DevOps: políticas de branch en el pull request** (C65, pasos 4, 5, 6, 7). Lección: Configure en el branch principal un mínimo de revisores sin autoaprobación, el restablecimiento de los votos en cada push, un build de validación obligatorio y un ítem de trabajo vinculado, para que la revisión (POP-02, pasos 5 y 6) y el registro del cambio (POP-03, paso 1) se exijan antes de integrar. Fuente: Microsoft Learn, documentación de Azure DevOps: Set and manage branch policies https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies
- **Haz · Codex CLI: sandbox y política de aprobación** (C66, pasos 2, 3). Lección: Al implementar con el agente (POP-02, paso 2), mantenga el sandbox restringido a la carpeta de trabajo, la red desactivada y la aprobación activa, y registre como excepción aprobada cualquier uso de danger-full-access o de --ask-for-approval never. Fuente: OpenAI, documentación de Codex: Agent approvals & security https://learn.chatgpt.com/docs/agent-approvals-security
- **Haz · Antigravity: permisos del agente y sandbox de terminal** (C67, paso 2). Lección: Al implementar con el agente (POP-02, paso 2), declare reglas de denegación para secretos y rutas sensibles, mantenga los comandos en el sandbox y use el preset Request Review donde el sandbox no esté disponible. Fuente: Google Antigravity, documentación: Permissions https://antigravity.google/docs/permissions

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[8]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[9], el CMMI[10] y el MPS.BR[11], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO/IEC 27002:2022, controles 5.3, 8.4 y 8.28[4]; ISO 9001:2026, cláusula 8.3.4[5]; ISO/IEC/IEEE 12207:2026, procesos 6.4.7 y 6.4.9[6]; CWE Top 25[7].

1. trunkbaseddevelopment.com. Trunk Based Development. https://trunkbaseddevelopment.com/
2. GitHub Docs. Creating a pull request template for your repository. https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository
3. Google. Code Review Developer Guide. https://google.github.io/eng-practices/review/
4. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
5. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
6. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
7. MITRE. CWE Top 25 Most Dangerous Software Weaknesses. https://cwe.mitre.org/top25/
8. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
9. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
10. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
11. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-02 · Codificación y revisión · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-codificacao
