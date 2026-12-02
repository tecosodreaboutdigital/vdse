---
documento: VDSE-POP-04
titulo: "Pipeline de CI/CD"
tipo: Procedimiento Operativo Estándar (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: es-419
origem: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-pipeline
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.es
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-04 · Pipeline de CI/CD
Instrucciones para agentes de código:
- Complete los campos entre corchetes con datos de la organización; no invente nombres, plazos ni metas.
- Mantenga la matriz de trazabilidad coherente con los pasos: cada paso genera un registro.
- No cite una cláusula o un control de norma sin verificar la fuente oficial.
- Mantenga el crédito y la licencia CC BY-NC 4.0 en el pie e indique los cambios realizados.
-->

# VDSE-POP-04 · Pipeline de CI/CD

Procedimiento Operativo Estándar del VDSE · Dimensión 08 · Integración, entrega y release

> Licencia [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es): puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor.

## Control del documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-04 (sustitúyalo por el código de su organización) |
| Título | Pipeline de CI/CD |
| Proceso en la escala VDSE | Dimensión 08 · Integración, entrega y release |
| Versión de la plantilla VDSE | 1.4 |
| Versión en la organización | [x.y] |
| Dueño del proceso | [nombre y cargo] |
| Nivel de madurez declarado | [2 \| 3 \| 4 \| 5] |
| Vigente desde | [AAAA-MM-DD] |
| Próxima revisión | [AAAA-MM-DD] |
| Clasificación | [uso interno] |

## 1. Objetivo

Garantizar que todo artefacto que llega a producción sea construido, verificado y rastreado por un pipeline automatizado, con quality gates proporcionales al nivel de madurez.

## 2. Alcance

Pipelines de integración y entrega de todos los productos, incluidos la infraestructura como código y los componentes de IA.

## 3. Términos y definiciones

- **CI/CD.** Integración y entrega continuas: cada cambio se integra, se prueba y se prepara para producción de forma automatizada.
- **Gate.** Punto de decisión al final de cada etapa: seguir, pivotar o cerrar, con base en la evidencia producida.
- **Lead time.** Tiempo entre el inicio de un ítem y su entrega. En el VDSE, se mide del pedido a producción; en las métricas DORA, del commit a producción.
- **Procedencia.** Registro verificable de cómo, dónde y a partir de qué fuentes se construyó un artefacto.
- **Quality gate.** Verificación automática en el pipeline que impide que un cambio avance si no se cumple un criterio de calidad.
- **SAST y DAST.** SAST analiza el código fuente sin ejecutarlo; DAST prueba la aplicación en ejecución, de afuera hacia adentro.
- **SBOM.** Software Bill of Materials. Inventario de los componentes y dependencias de un software.
- **SemVer.** Versionado semántico en el formato mayor.menor.parche, que señala la compatibilidad de cada versión.
- **SLSA.** Supply-chain Levels for Software Artifacts. Framework de niveles para proteger la cadena de producción de software.

## 4. Roles y responsabilidades

| Rol | Quién | Nombre en la organización |
|---|---|---|
| Ejecuta | Ingeniería o plataforma, que mantiene el pipeline | [nombre y cargo] |
| Aprueba | Tech lead en los cambios del pipeline; seguridad en las reglas de seguridad | [nombre y cargo] |
| Audita | Calidad | [nombre y cargo] |

## 5. Entradas

- Matriz de quality gates por nivel
- Estrategia de pruebas del Playbook
- Reglas de seguridad y de dependencias
- Política de retención de registros

## 6. Procedimiento

1. **Definir el pipeline como código.** Versionar y revisar la definición del pipeline como cualquier otro cambio.  
   Registro generado: Definición versionada. Exigido a partir del nivel 3.
2. **Commit.** Ejecutar lint, pruebas unitarias, SAST y escaneo de secretos.  
   Registro generado: Informes de lint, pruebas y SAST. Exigido a partir del nivel 2.
3. **Build.** Generar un artefacto inmutable, con versión semántica[1], escaneo de dependencias y SBOM[2].  
   Registro generado: Artefacto versionado, SBOM y escaneo de dependencias. Exigido a partir del nivel 2.
4. **Integración.** Ejecutar pruebas de integración, de contrato y de aceptación y, cuando haya IA, los evals.  
   Registro generado: Informes de pruebas y evals. Exigido a partir del nivel 3.
5. **Staging.** Desplegar el mismo artefacto y ejecutar pruebas end-to-end, de accesibilidad, DAST y de rendimiento.  
   Registro generado: Informes de end-to-end, DAST y rendimiento. Exigido a partir del nivel 3.
6. **Aprobación.** Registrar el gate humano o la aprobación automática por evidencia, según la clase del cambio en el POP-03.  
   Registro generado: Registro del gate o de la aprobación automática. Exigido a partir del nivel 3.
7. **Producción.** Desplegar con canary, pruebas de humo y monitoreo de SLO[3].  
   Registro generado: Registro del canary y de las pruebas de humo. Exigido a partir del nivel 4.
8. **Guardar las evidencias.** Conservar los logs, los informes y la procedencia del artefacto durante el plazo definido en la política.  
   Registro generado: Logs y procedencia conservados. Exigido a partir del nivel 3.

## 7. Criterios de salida

- Todos los quality gates en verde, o excepción aprobada y registrada
- Artefacto trazable al commit y a la CR
- Evidencias conservadas según la política

## 8. Exigencias por nivel de madurez

Cumpla las exigencias hasta el nivel declarado del equipo en este proceso. Las de los niveles superiores forman el plan de evolución. El nivel 1 es el punto de partida y no tiene procedimiento.

### Nivel 2 · Gestionado

- [ ] Build automatizado
- [ ] Versionado semántico
- [ ] Escaneo de dependencias
- [ ] Pruebas unitarias en los módulos críticos

### Nivel 3 · Definido

- [ ] CI/CD con quality gates
- [ ] Análisis estático de código en el pipeline
- [ ] Pruebas de aceptación, integración y contrato automatizadas
- [ ] DAST automatizado en staging
- [ ] Pipeline definido como código y logs conservados

### Nivel 4 · Medido

- [ ] SBOM por release y Scorecard en las dependencias
- [ ] Feature flags y canary
- [ ] Métricas DORA monitoreadas
- [ ] Control de pruebas inestables

### Nivel 5 · Optimizado

- [ ] Cadena de suministro con SLSA
- [ ] Entrega continua hasta producción, con aprobación basada en evidencia
- [ ] Procedencia firmada por una plataforma de build alojada, nivel Build L2 o superior de SLSA

## 9. Registros y evidencias

| Registro | Contenido | Dónde se guarda | Retención | Responsable |
|---|---|---|---|---|
| Definición del pipeline | Archivo versionado con historial de revisión | [sistema o carpeta] | [plazo] | [rol] |
| Ejecuciones | Log de cada ejecución con commit, versión y resultado de cada gate | [sistema o carpeta] | [plazo] | [rol] |
| Informes de pruebas y de seguridad | Resultados de pruebas, SAST, DAST y dependencias | [sistema o carpeta] | [plazo] | [rol] |
| SBOM y procedencia | Inventario de componentes y registro de cómo se construyó el artefacto[4] | [sistema o carpeta] | [plazo] | [rol] |
| Excepciones | Quality gate omitido con aprobación, motivo y plazo | [sistema o carpeta] | [plazo] | [rol] |

## 10. Indicadores

| Indicador | Meta | Frecuencia | Responsable |
|---|---|---|---|
| Lead time de cambios | [definir] | [mensual] | [rol] |
| Frecuencia de despliegue[5] | [definir] | [mensual] | [rol] |
| Ejecuciones en verde en el primer intento | [definir] | [mensual] | [rol] |
| Duración del pipeline | [definir] | [mensual] | [rol] |
| Pruebas inestables | [definir] | [mensual] | [rol] |
| Vulnerabilidades críticas abiertas | [definir] | [mensual] | [rol] |

## 11. Matriz de trazabilidad

| Paso | Registro generado | Norma y cláusula o control | A partir del nivel |
|---|---|---|---|
| 1. Definir el pipeline como código | Definición versionada | ISO/IEC 27002 8.32 · ISO/IEC/IEEE 12207 6.3.5 | Nivel 3 |
| 2. Commit | Informes de lint, pruebas y SAST | ISO/IEC 27002 8.28 y 8.25 (ciclo de vida seguro) | Nivel 2 |
| 3. Build | Artefacto versionado, SBOM y escaneo de dependencias | ISO/IEC 27002 8.8 (vulnerabilidades técnicas) · SLSA | Nivel 2 |
| 4. Integración | Informes de pruebas y evals | ISO/IEC/IEEE 12207 6.4.8 (integración) y 6.4.9 (verificación) | Nivel 3 |
| 5. Staging | Informes de end-to-end, DAST y rendimiento | ISO/IEC 27002 8.29 (pruebas de seguridad) | Nivel 3 |
| 6. Aprobación | Registro del gate o de la aprobación automática | ISO 9001 8.6 (liberación de los productos y servicios) | Nivel 3 |
| 7. Producción | Registro del canary y de las pruebas de humo | ISO 9001 8.6 · ISO/IEC/IEEE 12207 6.4.10 (transición) | Nivel 4 |
| 8. Guardar las evidencias | Logs y procedencia conservados | ISO 9001 7.5 · SLSA | Nivel 3 |

Títulos de cláusulas en traducción libre. El texto de las normas es pago y debe consultarse en la edición oficial.

## 12. Plantillas relacionadas

- Matriz de quality gates · archivo `procedimentos/templates/es/matriz_quality_gates.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Definition of Done por nivel · archivo `procedimentos/templates/es/definition_of_done_por_nivel.md`, en https://vdse.aboutdigital.com.br/es/procedimentos.html#modelos
- Estrategia de pruebas, en el Playbook

## 13. Casos reales relacionados

Casos públicos con fuente verificada, de la sección Qué hacer y qué evitar (https://vdse.aboutdigital.com.br/es/procedimentos.html#faca-evite). Señalar el paso que aborda un riesgo no significa afirmar que el procedimiento habría cambiado el desenlace.

- **Evita · Knight Capital, 2012: un despliegue incorrecto reactiva una función antigua** (C01, paso 7). Lección: Desplegar siempre por el pipeline y verificar el resultado. Eliminar el código muerto. Asignar un responsable a las alertas. Fuente: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evita → Haz · CrowdStrike, 2024: contenido de configuración sin despliegue gradual** (C02, paso 5). Lección: La configuración y el contenido son cambios: pruebas, clasificación de riesgo y ampliación gradual. Fuente: CrowdStrike, centro de remediación https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evita → Haz · Cloudflare, 2019: regla desplegada globalmente sin despliegue gradual** (C03, paso 4). Lección: Los cambios "rápidos por naturaleza" también siguen un camino gradual, con una excepción de emergencia explícita. Fuente: Cloudflare, 2 de julio de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evita → Haz · Cloudflare, 2025: un cambio de permisos genera un archivo de configuración inválido** (C04, pasos 4, 5). Lección: Un cambio de permisos o de datos es un cambio de producción. Los artefactos generados automáticamente necesitan validación antes de propagarse. Fuente: Cloudflare, 18 de noviembre de 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Evita → Haz · Google Cloud, 2025: código nuevo sin feature flag y sin manejo de errores** (C05, paso 5). Lección: Desplegar sin exponer y activar mediante flag. Validar los datos replicados globalmente. Fuente: Google Cloud, incidente del 12 de junio de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evita · Healthcare.gov, 2013: lanzamiento sin verificar los requisitos de rendimiento** (C11, paso 6). Lección: Gates con criterio objetivo y pruebas de carga como evidencia antes del lanzamiento. Fuente: GAO-14-694, Healthcare.gov https://www.gao.gov/products/gao-14-694
- **Evita · Uber, 2014 y 2016: clave de nube con privilegio total en un repositorio de código** (C15, paso 2). Lección: Secretos fuera del código, mínimo privilegio, MFA y escaneo de secretos en el pipeline. Fuente: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Evita · Equifax, 2017: corrección crítica no aplicada** (C17, pasos 3, 4). Lección: Inventario de dependencias, plazo de corrección e inventario de certificados. Fuente: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Evita → Haz · CircleCI, 2023: la sesión robada de un ingeniero da acceso a producción** (C18, paso 8). Lección: Acceso a producción mínimo y auditado. Los secretos en CI concentran riesgo y exigen rotación. Fuente: CircleCI, informe del incidente https://circleci.com/blog/jan-4-2023-incident-report/
- **Evita · SolarWinds, 2020: implante en el servidor de build** (C20, pasos 3, 8). Lección: Build aislado, reproducible y con procedencia verificable. Fuente: CrowdStrike, SUNSPOT https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/
- **Evita → Haz · Codecov, 2021: script de carga adulterado** (C21, pasos 3, 4). Lección: Verificar la integridad de todo lo que el pipeline descarga y ejecuta. Fuente: Codecov, actualización de seguridad https://about.codecov.io/security-update/
- **Evita · xz utils, 2024: backdoor en versiones publicadas** (C22, pasos 3, 4). Lección: Inventario de dependencias (SBOM), versiones fijadas y seguimiento de alertas. Fuente: CISA, xz utils https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094
- **Evita · tj-actions/changed-files, 2025: GitHub Action de terceros comprometida** (C23, pasos 1, 3). Lección: Revisar los permisos de los workflows y tratar los logs como datos sensibles. Fijar las actions de terceros por hash de commit es la práctica de la guía de hardening de GitHub citada por la CISA. Fuente: CISA, tj-actions y reviewdog https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction
- **Evita · Shai-Hulud, 2025: gusano en el ecosistema npm** (C24, pasos 3, 4). Lección: Revisión de dependencias, versiones fijadas y MFA robusta en las cuentas de publicación. Fuente: CISA, npm y Shai-Hulud https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem
- **Evita · Nx "s1ngularity", 2025: workflow vulnerable y CLI de IA usadas contra el desarrollador** (C25, paso 1). Lección: Un workflow de CI es código de producción. Los agentes de IA no se ejecutan con permisos amplios en máquinas que guardan secretos. Fuente: Nx, aviso de seguridad oficial https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c
- **Evita → Haz · Extensión Amazon Q para VS Code, 2025: código malicioso en una versión oficial** (C26, paso 1). Lección: Tokens de CI con alcance mínimo. Confirmación humana para las acciones de riesgo de los agentes. Fuente: AWS, boletín AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Evita · Lovable, 2025: RLS insuficiente en aplicaciones generadas (CVE-2025-48757)** (C29, paso 4). Lección: El código generado pasa por los mismos gates. En el checklist de revisión: RLS activa, políticas restrictivas y ninguna clave privilegiada en el cliente. Fuente: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Evita · Veracode, 2025: seguridad del código generado por IA** (C31, paso 4). Lección: SAST y revisión humana obligatorios para el código generado. Fuente: Veracode, informe de 2025 https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Haz · Amazon: despliegues seguros sin intervención manual** (C39, pasos 1, 2, 3, 4, 5, 6, 7). Fuente: AWS Builder Center, despliegues seguros https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Haz · Google: verificación de procedencia en el despliegue (Binary Authorization for Borg)** (C43, pasos 7, 8). Fuente: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg
- **Haz · npm y GitHub, 2023: procedencia firmada de paquetes** (C44, paso 8). Fuente: GitHub, procedencia de paquetes npm https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/
- **Haz · DORA, 2016 y 2017: desarrollo basado en trunk y branches de vida corta** (C52, pasos 2, 4). Lección: Mantenga pocos branches activos e integre al trunk al menos una vez al día. Fuente: DORA, Capabilities: Trunk-based development https://dora.dev/capabilities/trunk-based-development/
- **Evita · Rite Aid, 2021: agendamiento de vacunas inaccesible para lectores de pantalla y teclado** (C57, pasos 4, 5). Lección: Incorpore la verificación de accesibilidad al pipeline y bloquee la publicación de un flujo crítico con una barrera conocida. Fuente: DOJ, acuerdo con Rite Aid en el marco de la ADA (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Haz · Governo Digital, 2016: accesibilidad exigida y verificada en la contratación de desarrollo web** (C61, pasos 4, 5, 8). Lección: Haga de la accesibilidad un criterio de aceptación, con verificación automática en la recepción y una muestra humana para lo que la herramienta no alcanza. Fuente: Governo Digital, Boas Práticas para Acessibilidade Digital na Contratação de Desenvolvimento WEB (v1.0, 2016) https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/acessibilidade-digital/Cartilhaversao1.0.pdf
- **Haz · Vercel: despliegue de vista previa e Instant Rollback** (C62, paso 5). Lección: Antes de desplegar (POP-05, paso 4), verifique la versión en una vista previa o en un despliegue de producción aún no promovido y deje identificado el despliegue anterior al que Instant Rollback volverá en el paso 6. Fuente: Vercel, documentación: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback

## 14. Aviso sobre certificación

Los POPs del VDSE ayudan a producir las evidencias que piden las auditorías y evaluaciones. No certifican a la empresa, no garantizan la conformidad ni equivalen a ningún nivel de ISO, CMMI o MPS.BR. La certificación en normas como la ISO 9001 y la ISO/IEC 27001 evalúa el sistema de gestión de la organización y la otorgan organismos de certificación independientes; la propia ISO no realiza certificaciones[9]. La madurez de procesos se evalúa con otros modelos, como la familia ISO/IEC 33000[10], el CMMI[11] y el MPS.BR[12], cada uno con sus propias reglas de evaluación.

## 15. Normas y referencias

ISO/IEC 27002:2022, controles 8.8, 8.25, 8.28 y 8.29[6]; ISO 9001:2026, cláusula 8.6[7]; ISO/IEC/IEEE 12207:2026, procesos 6.4.8 y 6.4.9[8]; SLSA v1.2[4].

1. semver.org. Semantic Versioning 2.0.0. https://semver.org/
2. CISA. Software Bill of Materials (SBOM). https://www.cisa.gov/sbom
3. Jez Humble. What is Continuous Delivery?. https://continuousdelivery.com/
4. OpenSSF. SLSA v1.2, Build Track basics. https://slsa.dev/spec/v1.2/build-track-basics
5. DORA. DORA’s software delivery performance metrics. https://dora.dev/guides/dora-metrics/
6. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
7. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
8. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
9. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
10. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
11. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
12. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-04 · Pipeline de CI/CD · plantilla VDSE 1.4, diciembre de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Con licencia Creative Commons Atribución-NoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.es. Puede copiarse, adaptarse y compartirse con fines no comerciales, con crédito al autor, enlace a la licencia e indicación de los cambios. Para uso comercial, contacte al autor.
Origen: https://vdse.aboutdigital.com.br/es/procedimentos.html#pop-pipeline
