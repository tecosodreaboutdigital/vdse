---
documento: VDSE-SOP-05
titulo: "Release and rollback"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-release
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-05 · Release and rollback
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-05 · Release and rollback

VDSE Standard Operating Procedure · Dimension 08 · Integration, delivery and release

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-05 (replace with your organization's code) |
| Title | Release and rollback |
| Process in the VDSE scale | Dimension 08 · Integration, delivery and release |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Release versions in a controlled, communicated and reversible way, separating code deployment from feature release to users.

## 2. Scope

Product releases, published APIs and configuration changes that affect users.

## 3. Terms and definitions

- **API.** Application Programming Interface. The contract through which systems exchange data and functions.
- **Definition of Done.** The state in which the work meets the quality measures required to be considered complete and submitted to the gate.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | Release owner on the team | [name and role] |
| Approved by | Product owner and tech lead | [name and role] |
| Audited by | Quality | [name and role] |

## 5. Inputs

- Release candidate approved in the pipeline
- Changelog
- Rollback plan
- Release and rollback criteria

## 6. Procedure

1. **Define version and content.** Assign the semantic version and update the changelog.  
   Record produced: Changelog. Required from level 2.
2. **Confirm the release.** Check quality gates, Definition of Done and the gate record.  
   Record produced: Gate record and Definition of Done. Required from level 3.
3. **Prepare the rollback.** Review the rollback plan and the objective rollback criterion, for example errors above the SLO.  
   Record produced: Rollback plan. Required from level 3.
4. **Deploy without exposing.** Deploy with feature flags turned off[1] or as a canary to a small share of users[2].  
   Record produced: Canary or flag record. Required from level 4.
5. **Expand.** Increase exposure gradually while the indicators stay within the expected range.  
   Record produced: Exposure and indicator record. Required from level 4.
6. **Roll back if needed.** Turn off the flag or revert the version as soon as the rollback criterion is met, and record the reason.  
   Record produced: Rollback record. Required from level 3.
7. **Communicate.** Publish the release notes to users and stakeholders.  
   Record produced: Release notes published. Required from level 3.
8. **Clean up.** Remove release flags that have served their purpose.  
   Record produced: Flag inventory updated. Required from level 4.

## 7. Exit criteria

- Version and changelog published
- Full exposure or rollback recorded
- Old release flags removed

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Semantic versioning
- [ ] Automated build
- [ ] Record of the version deployed in each environment

### Level 3 · Defined

- [ ] Changelog
- [ ] Documented rollback
- [ ] Rollback rehearsed in staging

### Level 4 · Measured

- [ ] Feature flags and canary
- [ ] Deployment without a maintenance window
- [ ] Rollback criteria monitored during expansion

### Level 5 · Optimized

- [ ] Automated progressive releases
- [ ] Evidence-based automatic expansion and rollback

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| Changelog and release notes | What changed in each version | [system or folder] | [period] | [role] |
| Rollback plan | Steps, owner and rollback criterion | [system or folder] | [period] | [role] |
| Exposure record | Percentage of users per stage and indicators observed | [system or folder] | [period] | [role] |
| Rollback record | Reason, time and version restored | [system or folder] | [period] | [role] |
| Flag inventory | Active flags, purpose, owner and planned removal date | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Releases rolled back per period | [define] | [monthly] | [role] |
| Recovery time after rollback | [define] | [monthly] | [role] |
| Average age of release flags | [define] | [monthly] | [role] |
| Change failure rate | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Define version and content | Changelog | ISO/IEC/IEEE 12207 6.3.5 (configuration management) | Level 2 |
| 2. Confirm the release | Gate record and Definition of Done | ISO 9001 8.6 (release of products and services) | Level 3 |
| 3. Prepare the rollback | Rollback plan | ISO/IEC 27002 8.32 | Level 3 |
| 4. Deploy without exposing | Canary or flag record | ISO/IEC 20000-1 8.5.3 (release and deployment management) | Level 4 |
| 5. Expand | Exposure and indicator record | ISO/IEC/IEEE 12207 6.4.10 (transition) | Level 4 |
| 6. Roll back if needed | Rollback record | ISO 9001 8.7 (control of nonconforming outputs) | Level 3 |
| 7. Communicate | Release notes published | ISO/IEC 20000-1 8.5.3 | Level 3 |
| 8. Clean up | Flag inventory updated | ISO/IEC 27002 8.9 (configuration management) | Level 4 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- Rollback plan · file `procedimentos/templates/en/plano_rollback.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Definition of Done by level · file `procedimentos/templates/en/definition_of_done_por_nivel.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't · Knight Capital, 2012: incorrect deployment reactivates an old function** (C01, steps 4, 6). Lesson: Always deploy through the pipeline and verify the result. Remove dead code. Give alerts an owner. Source: SEC, press release on Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Don't → Do · CrowdStrike, 2024: configuration content without gradual rollout** (C02, step 5). Lesson: Configuration and content are changes: testing, risk classification and gradual expansion. Source: CrowdStrike, remediation hub https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Don't → Do · Cloudflare, 2019: rule deployed globally without gradual rollout** (C03, steps 5, 6). Lesson: Changes that are "fast by nature" also follow a gradual path, with an explicit emergency exception. Source: Cloudflare, July 2, 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Don't → Do · Google Cloud, 2025: new code without a feature flag and without error handling** (C05, step 4). Lesson: Deploy without exposing, and activate by flag. Validate globally replicated data. Source: Google Cloud, June 12, 2025 incident https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Don't → Do · Roblox, 2021: 73 hours offline and telemetry dependent on the system that failed** (C09, step 4). Lesson: Observability must survive the failure of what it observes. Source: Roblox, return to service https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Don't · TSB, 2018: all-at-once migration** (C10, steps 2, 5). Lesson: Verifiable readiness criteria, gradual expansion and third-party oversight. Source: TSB, publication of the review https://www.tsb.co.uk/news-releases/slaughter-and-may.html
- **Do · Amazon: safe deployments without manual intervention** (C39, steps 4, 5, 6). Source: AWS Builder Center, safe deployments https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Do · Google and Netflix: automated canary analysis (Kayenta)** (C40, steps 5, 6). Source: Google Cloud, Kayenta https://cloud.google.com/blog/products/gcp/introducing-kayenta-an-open-automated-canary-analysis-tool-from-google-and-netflix
- **Don't · Rite Aid, 2021: vaccine scheduling inaccessible to screen readers and keyboards** (C57, step 2). Lesson: Put accessibility checks in the pipeline and block publication of a critical flow with a known barrier. Source: DOJ, ADA agreement with Rite Aid (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Don't → Do · Central Bank of Brazil, 2025: MED 2.0 traces funds beyond the first account** (C60, step 5). Lesson: Measure the effectiveness of each mechanism in production and adjust the design when the data shows where it stops reaching the problem. Source: Central Bank of Brazil, Vote 105/2025-BCB (MED and Pix keys) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf
- **Do · Vercel: preview deployments and Instant Rollback** (C62, steps 3, 4, 6). Lesson: Before deploying (SOP-05, step 4), check the version in a preview or in a production deployment not yet promoted, and identify the previous deployment that Instant Rollback will return to in step 6. Source: Vercel, documentation: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback
- **Do · Netlify: Deploy Previews, rollback and locked deploys** (C63, steps 4, 6). Lesson: Review the change in the pull request's Deploy Preview (SOP-02, step 5) and, after a rollback in production (SOP-05, step 6), lock the published deploy so that the next push with auto publishing does not overwrite the restored version. Source: Netlify, documentation: Deploy Previews https://docs.netlify.com/deploy/deploy-types/deploy-previews/

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[7]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[8], CMMI[9] and MPS.BR[10], each with its own assessment rules.

## 15. Standards and references

ISO 9001:2026, clause 8.6[3]; ISO/IEC 20000-1:2018, clause 8.5.3[4]; ISO/IEC 27002:2022, control 8.32[5]; ISO/IEC/IEEE 12207:2026, process 6.4.10[6].

1. Pete Hodgson. Feature Toggles (aka Feature Flags). https://martinfowler.com/articles/feature-toggles.html
2. Danilo Sato. Canary Release. https://martinfowler.com/bliki/CanaryRelease.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
6. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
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

VDSE-SOP-05 · Release and rollback · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-release
