---
documento: VDSE-SOP-03
titulo: "Change management"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-mudancas
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-03 · Change management
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-03 · Change management

VDSE Standard Operating Procedure · Dimension 08 · Integration, delivery and release

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-03 (replace with your organization's code) |
| Title | Change management |
| Process in the VDSE scale | Dimension 08 · Integration, delivery and release |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Ensure that every change in production is recorded, classified, assessed for impact and risk, approved by someone with authority and reversible.

## 2. Scope

Changes to code, configuration, infrastructure, data and AI models that affect production, including emergency changes.

## 3. Terms and definitions

- **Change advisory board.** A group that assesses or coordinates changes across teams. Also called a CAB.
- **DORA.** DevOps Research and Assessment. A research program, now part of Google Cloud, that defines software delivery performance metrics.
- **Feature flag.** A switch that turns a feature on or off in production without a new deploy, allowing gradual release and fast rollback.
- **Post-mortem.** A blameless analysis of an incident: what happened, why it happened and which actions prevent it from happening again.
- **Rollback.** Reverting to a previous version or configuration that is known and stable.
- **SLO.** Service Level Objective. A reliability target for a service, such as availability or latency.
- **Smoke test.** A quick check of the essentials right after a deploy, to confirm the system is up.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | The team responsible for the service, based on the CR opened by the requester | [name and role] |
| Approved by | Peer reviewer for low-risk changes; service owner for high-risk ones. The change advisory board coordinates changes across teams | [name and role] |
| Audited by | Quality or internal audit | [name and role] |

## 5. Inputs

- Published change classes and risk criteria
- Pull request or CR
- Plan for rollback
- Change calendar, when teams depend on each other

## 6. Procedure

1. **Record.** Open the CR, or use the pull request itself as the record, with a description, reason and linked item.  
   Record produced: CR or pull request. Required from level 2.
2. **Classify.** Classify the change as standard (pre-approved, low-risk and repeatable), normal or emergency, according to published criteria.  
   Record produced: Class recorded in the CR. Required from level 3.
3. **Assess impact and risk.** Identify the services, data, users, security and dependencies affected and, if needed, the execution window.  
   Record produced: Risk assessment. Required from level 3.
4. **Plan the rollback.** Define a tested rollback or deactivation through a feature flag, with an objective criterion for rolling back.  
   Record produced: Rollback plan. Required from level 3.
5. **Approve.** Record approval by someone with authority who is not the person executing the change. The DORA research indicates that peer review recorded on the platform satisfies segregation of duties and that heavyweight external approvals tend to slow delivery, with no evidence that they reduce the failure rate[1].  
   Record produced: Named approval recorded. Required from level 2.
6. **Execute through the pipeline.** Deploy only through the pipeline, with active monitoring.  
   Record produced: Pipeline log. Required from level 2.
7. **Verify the result.** Check smoke tests, SLOs and indicators. If the criterion fails, roll back.  
   Record produced: Smoke test and indicator results. Required from level 3.
8. **Close and learn.** Record the result in the CR. A failed change triggers a post-mortem using the Playbook template; an emergency change goes through a later review.  
   Record produced: CR closed and post-mortem. Required from level 3.

## 7. Exit criteria

- CR or pull request with class, risk, approval and result
- Rollback available and tested
- Changelog updated
- Post-mortem opened for each failed change

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Every change in production goes through version control with review
- [ ] Record of each change with approval by someone other than the author

### Level 3 · Defined

- [ ] Documented rollback
- [ ] Changelog
- [ ] Change classes (standard, normal, emergency) and published risk criteria
- [ ] Impact assessment recorded for normal changes

### Level 4 · Measured

- [ ] Deployment without a maintenance window
- [ ] DORA metrics tracked, especially change failure rate and recovery time
- [ ] Standard changes approved by the pipeline when the checks pass

### Level 5 · Optimized

- [ ] Evidence-based approval
- [ ] Automated progressive releases, with automatic rollback

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| CR or pull request | Description, reason, class, linked item | [system or folder] | [period] | [role] |
| Risk assessment | Impacts, dependencies and window, where applicable | [system or folder] | [period] | [role] |
| Approval | Who approved, when and in which class | [system or folder] | [period] | [role] |
| Execution | Pipeline log with the deployed version | [system or folder] | [period] | [role] |
| Verification | Results of the smoke tests and indicators after the change | [system or folder] | [period] | [role] |
| Post-mortem | For failed changes, without assigning blame | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Change failure rate | [define] | [monthly] | [role] |
| Failed deployment recovery time | [define] | [monthly] | [role] |
| Changes promoted without manual approval, by risk class[1] | [define] | [monthly] | [role] |
| Time waiting for approval | [define] | [monthly] | [role] |
| Emergency changes per period | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Record | CR or pull request | ISO/IEC 27002 8.32 · ISO/IEC 20000-1 8.5.1 | Level 2 |
| 2. Classify | Class recorded in the CR | ISO/IEC 20000-1 8.5.1 | Level 3 |
| 3. Assess impact and risk | Risk assessment | ISO 9001 8.5.6 (control of changes) · ISO/IEC 27002 8.32 | Level 3 |
| 4. Plan the rollback | Rollback plan | ISO/IEC 27002 8.32 | Level 3 |
| 5. Approve | Named approval recorded | ISO 9001 8.5.6 and 8.3.6 · ISO/IEC 27002 5.3 | Level 2 |
| 6. Execute through the pipeline | Pipeline log | ISO/IEC/IEEE 12207 6.3.5 (configuration management) | Level 2 |
| 7. Verify the result | Smoke test and indicator results | ISO 9001 8.5.6 | Level 3 |
| 8. Close and learn | CR closed and post-mortem | ISO 9001 10.2 (nonconformity and corrective action) | Level 3 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- Change request (CR) · file `procedimentos/templates/en/change_request.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Rollback plan · file `procedimentos/templates/en/plano_rollback.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Post-mortem and Gate record, in the Playbook

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't · Knight Capital, 2012: incorrect deployment reactivates an old function** (C01, step 6). Lesson: Always deploy through the pipeline and verify the result. Remove dead code. Give alerts an owner. Source: SEC, press release on Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Don't → Do · CrowdStrike, 2024: configuration content without gradual rollout** (C02, step 2). Lesson: Configuration and content are changes: testing, risk classification and gradual expansion. Source: CrowdStrike, remediation hub https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Don't → Do · Cloudflare, 2019: rule deployed globally without gradual rollout** (C03, step 2). Lesson: Changes that are "fast by nature" also follow a gradual path, with an explicit emergency exception. Source: Cloudflare, July 2, 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Don't → Do · Cloudflare, 2025: permission change generates an invalid configuration file** (C04, step 3). Lesson: A permission or data change is a production change. Automatically generated artifacts need validation before they propagate. Source: Cloudflare, November 18, 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Don't → Do · AWS S3, 2017: operational command with incorrect input** (C06, steps 1, 2, 3). Lesson: Manual operation in production is a change. Operational tools need limits. Monitoring cannot depend on what it monitors. Source: AWS, S3 in 2017 https://aws.amazon.com/message/41926/
- **Don't → Do · AWS DynamoDB, 2025: race condition in DNS automation** (C07, step 3). Lesson: Automation also needs limits on what it can do and failure testing. Source: AWS, DynamoDB in 2025 https://aws.amazon.com/message/101925/
- **Don't → Do · Facebook, 2021: defective audit tool lets a global command through** (C08, step 5). Lesson: Automated approval controls also need testing. Recovery exercises at scale. Source: Meta, October 4, 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Don't → Do · Roblox, 2021: 73 hours offline and telemetry dependent on the system that failed** (C09, steps 2, 3). Lesson: Observability must survive the failure of what it observes. Source: Roblox, return to service https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Don't → Do · GitLab.com, 2017: backups that did not restore** (C12, step 8). Lesson: A backup only counts with a tested restore and an owner. Source: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Don't → Do · Atlassian, 2022: deletion script with the wrong identifiers** (C13, steps 3, 4). Lesson: Review covers the intent and the input data. Destructive operations must have reversible deletion and recovery rehearsals. Source: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Don't → Do · Replit, 2025: agent deletes production database during a freeze** (C27, step 5). Lesson: A freeze declared in writing does not replace a technical block. Separate environments and an agent without production credentials. Source: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Do · Google SRE: blameless post-mortem culture** (C42, step 8). Source: Google SRE, post-mortem culture https://sre.google/sre-book/postmortem-culture/
- **Don't → Do · Amber Electric, 2021: defect in a data routine multiplies the DynamoDB bill** (C50, steps 3, 7, 8). Lesson: Track each service's cost side by side with usage metrics and check both after every change. Source: Amber, It all started with a very large AWS bill https://www.amber.com.au/blog/amber-engineering-blog-it-all-started-with-a-very-large-aws-bill
- **Don't · Ministry of Health, 2022: vulnerability in a registration system and late notice to data subjects** (C54, step 8). Lesson: Test the access control of every system with personal data before publishing it, and keep a response procedure that notifies data subjects within the deadline and with the required content. Source: ANPD, Circuito Deliberativo 37/2025: Vote No. 47/2025/DIR-IM/CD (public version) https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2025/cd-37-2025-votos.pdf
- **Do · ANPD, 2024: regulation on reporting and recording security incidents** (C56, steps 1, 8). Lesson: Keep an incident log with the regulation's minimum fields and a reporting procedure that fits within three business days. Source: Ministry of Justice, Digital Library: Resolution CD/ANPD No. 15/2024 (full text) https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html
- **Do · Terraform: plan before apply and state locking** (C64, steps 3, 6). Lesson: When provisioning through code (SOP-01, step 4), generate and save the plan, attach it to the impact assessment (SOP-03, step 3) and apply that same file through the pipeline, on a backend with state locking enabled. Source: HashiCorp, Terraform documentation: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan
- **Do · Azure DevOps: branch policies on pull requests** (C65, step 1). Lesson: On the main branch, configure minimum reviewers without self-approval, vote reset on every push, a required validation build and linked work items, so that review (SOP-02, steps 5 and 6) and change registration (SOP-03, step 1) are required before merging. Source: Microsoft Learn, Azure DevOps documentation: Set and manage branch policies https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[7]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[8], CMMI[9] and MPS.BR[10], each with its own assessment rules.

## 15. Standards and references

ISO/IEC 27002:2022, control 8.32[2]; ISO 9001:2026, clauses 8.3.6 and 8.5.6[3]; ISO/IEC 20000-1:2018, clause 8.5.1[4]; ISO/IEC/IEEE 12207:2026, process 6.3.5[5]. Changes to the management system itself follow clause 6.3 of ISO/IEC 27001:2022 and ISO 9001:2026[6].

1. DORA. Streamlining change approval. https://dora.dev/capabilities/streamlining-change-approval/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
6. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
7. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
8. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
9. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
10. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro (Brazilian Software Process Improvement). https://mpsbr.softex.br/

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

VDSE-SOP-03 · Change management · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-mudancas
