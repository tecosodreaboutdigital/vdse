---
documento: VDSE-SOP-06
titulo: "Upstream and downstream flow"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-fluxo
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-06 · Upstream and downstream flow
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-06 · Upstream and downstream flow

VDSE Standard Operating Procedure · Dimension 08 · Integration, delivery and release, with dimensions 10 and 12

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-06 (replace with your organization's code) |
| Title | Upstream and downstream flow |
| Process in the VDSE scale | Dimension 08 · Integration, delivery and release, with dimensions 10 and 12 |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Make the flow of work visible and measure it from request to operation, limiting work in progress to reduce queues, lead time and variability.

## 2. Scope

The upstream, from discovery to prioritization, and the downstream, from integration to operation, of each product. This SOP links the six-stage cycle of the Framework to the DORA metrics of dimension 08.

## 3. Terms and definitions

- **Upstream and downstream.** In the value stream, upstream is what comes before the code (discovery, specification, prioritization) and downstream is what comes after (integration, delivery, operation).
- **WIP.** Work in progress: the number of items started and not yet finished.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | Product team | [name and role] |
| Approved by | Product owner, who sets the priority | [name and role] |
| Audited by | Quality or project management office | [name and role] |

## 5. Inputs

- VDSE cycle stages, from Discover to Learn
- Prioritized backlog
- Team capacity
- Available DORA metrics

## 6. Procedure

1. **Map the flow.** Represent the cycle stages as visible columns, from request to production.  
   Record produced: Flow board. Required from level 3.
2. **Limit work in progress.** Set a WIP limit per column according to capacity[1].  
   Record produced: Limits recorded on the board. Required from level 3.
3. **Pull the work.** Start an item only when there is room in the column, and flag blocked items.  
   Record produced: Movement history. Required from level 3.
4. **Record dates.** Record the start and end of each item at each stage.  
   Record produced: Dates per item. Required from level 2.
5. **Measure.** Calculate lead time and variability from request to production, and the DORA metrics downstream[2].  
   Record produced: Metrics report. Required from level 4.
6. **Analyze the constraint.** Discuss queues and bottlenecks in the retrospective and act on the main constraint.  
   Record produced: Retrospective minutes. Required from level 3.
7. **Adjust limits.** Lower the limits when they are met with room to spare.  
   Record produced: Limit history. Required from level 4.

## 7. Exit criteria

- Flow board updated
- Lead time and variability calculated for the period
- Improvement actions with owner and deadline

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Single backlog
- [ ] Start and end dates recorded per item

### Level 3 · Defined

- [ ] Gates recorded
- [ ] Visible flow from request to production, with WIP limits per stage

### Level 4 · Measured

- [ ] DORA metrics tracked
- [ ] Lead time and variability measured end to end

### Level 5 · Optimized

- [ ] Portfolio decisions informed by continuous evidence
- [ ] Flow improvement experiments with recorded results

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| Flow board | History of items, columns and limits | [system or folder] | [period] | [role] |
| Dates per item | Start and end at each stage | [system or folder] | [period] | [role] |
| Metrics report | Lead time, variability, throughput and DORA for the period | [system or folder] | [period] | [role] |
| Retrospective minutes | Constraint analyzed and actions defined | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Lead time from request to production and its variability | [define] | [monthly] | [role] |
| Throughput per period | [define] | [monthly] | [role] |
| Average WIP per stage | [define] | [monthly] | [role] |
| Blocked time | [define] | [monthly] | [role] |
| The five DORA metrics | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Map the flow | Flow board | ISO/IEC/IEEE 12207 6.3.2 (project assessment and control) | Level 3 |
| 2. Limit work in progress | Limits recorded on the board | ISO/IEC/IEEE 12207 6.3.2 | Level 3 |
| 3. Pull the work | Movement history | ISO/IEC/IEEE 12207 6.3.2 | Level 3 |
| 4. Record dates | Dates per item | ISO 9001 9.1 (monitoring, measurement, analysis and evaluation) | Level 2 |
| 5. Measure | Metrics report | ISO/IEC/IEEE 12207 6.3.7 (measurement) · ISO 9001 9.1 | Level 4 |
| 6. Analyze the constraint | Retrospective minutes | ISO 9001 10.2 | Level 3 |
| 7. Adjust limits | Limit history | ISO 9001 10.1 (continual improvement) | Level 4 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- SOP template · file `procedimentos/templates/en/modelo_pop.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Definition of Done by level · file `procedimentos/templates/en/definition_of_done_por_nivel.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't · METR, 2025: perceived gain differs from measured gain** (C33, step 5). Lesson: Measure against a baseline instead of relying on impressions. Source: METR, 2025 https://arxiv.org/abs/2507.09089
- **Do · BBC Worldwide, 2012: WIP limits derived from the constraint and measured lead time** (C45, steps 1, 2, 3, 4, 5, 6, 7). Lesson: Derive the WIP limit from the stage that is the constraint and measure lead time with a defined start and end. Source: Middleton and Joyce, IEEE Transactions on Engineering Management, 2012 (peer-reviewed version in the Queen's University Belfast repository) https://pureadmin.qub.ac.uk/ws/files/724967/Lean%20Software%20Management%20BBC%20Worldwide%20Case%20Study%20Feb%202011.pdf
- **Do · Siemens Health Services, 2014: continuous flow with WIP limits instead of velocity** (C46, steps 2, 3, 4, 5, 6). Lesson: Limit work in progress and track cycle time percentiles to make delivery predictable. Source: Siemens Health Services (Bennet Vallet), InfoQ, Kanban at Scale https://www.infoq.com/articles/kanban-siemens-health-services
- **Do · DORA: work-in-process limits and lead time variability** (C47, steps 1, 2, 3, 5, 6, 7). Lesson: Use the WIP limit to expose obstacles and track the mean and variability of lead time. Source: DORA, Capabilities: Work in process limits https://dora.dev/capabilities/wip-limits/
- **Don't → Do · Central Bank of Brazil, 2025: MED 2.0 traces funds beyond the first account** (C60, steps 5, 6). Lesson: Measure the effectiveness of each mechanism in production and adjust the design when the data shows where it stops reaching the problem. Source: Central Bank of Brazil, Vote 105/2025-BCB (MED and Pix keys) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[5]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[6], CMMI[7] and MPS.BR[8], each with its own assessment rules.

## 15. Standards and references

ISO 9001:2026, clause 9.1[3]; ISO/IEC/IEEE 12207:2026, processes 6.3.2 and 6.3.7[4]; DORA[2].

1. DORA. Work in process limits. https://dora.dev/capabilities/wip-limits/
2. DORA. DORA’s software delivery performance metrics. https://dora.dev/guides/dora-metrics/
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
5. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
6. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
7. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
8. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro (Brazilian Software Process Improvement). https://mpsbr.softex.br/

## 16. Revision history

| Version | Date | Description of the change | Owner |
|---|---|---|---|
| VDSE 1.4 | 2026-12-01 | Template published by VDSE. | Fernando “Teco” Sodré · About Digital Inovação em Negócios |
| [1.0] | [YYYY-MM-DD] | [Adaptation for the organization] | [name] |

## 17. Approval

| Role | Name | Signature | Date |
|---|---|---|---|
| Prepared by |  |  |  |
| Reviewed by |  |  |  |
| Approved by |  |  |  |

---

VDSE-SOP-06 · Upstream and downstream flow · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-fluxo
