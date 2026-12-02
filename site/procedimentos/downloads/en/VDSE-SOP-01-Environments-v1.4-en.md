---
documento: VDSE-SOP-01
titulo: "Environments"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-ambientes
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-01 · Environments
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-01 · Environments

VDSE Standard Operating Procedure · Dimension 07 · Environments and hosting

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-01 (replace with your organization's code) |
| Title | Environments |
| Process in the VDSE scale | Dimension 07 · Environments and hosting |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Keep the development, staging and production environments separate, reproducible and with data suited to the purpose of each, so that every change is tested without exposing customers and real data.

## 2. Scope

All environments that run product code, including ephemeral environments and agent sandboxes, on in-house infrastructure or in the cloud.

## 3. Terms and definitions

- **Corrective action.** An action that eliminates the cause of a nonconformity to prevent it from recurring, with an owner, a deadline and a check of its effectiveness.
- **Ephemeral environment.** A complete environment created automatically for each pull request and destroyed after the review.
- **Infrastructure as code.** Environments and servers described in versioned files and created automatically, instead of configured by hand.
- **Internal audit.** A systematic assessment conducted by the organization itself, or on its behalf, to verify that the management system meets the requirements.
- **ISO/IEC.** International standards published by ISO and IEC, such as the 27000 series, on information security, and the 25000 series, on software quality.
- **Nonconformity.** Failure to meet a requirement of a standard, contract or internal procedure, identified in an audit or in operations.
- **Pull request.** A request to merge a change into the main code base, reviewed before the merge.
- **RPO and RTO.** RPO: how much data can be lost in a disaster. RTO: how quickly the service needs to be back.
- **Segregation of duties.** Separating who performs an activity from who approves it, to reduce error and fraud.
- **SOP.** Standard Operating Procedure. A document that describes the objective, scope, roles, steps, records and criteria of a recurring process.
- **Staging.** An environment as close as possible to production, used to validate the release candidate.
- **Twelve-Factor.** Twelve principles for cloud applications, such as configuration through environment variables and parity between environments.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | Platform engineering or the product team itself | [name and role] |
| Approved by | Tech lead and the person responsible for information security | [name and role] |
| Audited by | Quality or internal audit | [name and role] |

## 5. Inputs

- Environment inventory
- Role-based access policy
- Data classification from dimension 06 of the scale
- RPO and RTO targets, for critical services

## 6. Procedure

1. **Take inventory.** Record each environment with its purpose, owner, who has access and what type of data it holds.  
   Record produced: Environment inventory. Required from level 2.
2. **Separate and restrict.** Keep production access minimal, named and logged. Writing to production outside the pipeline requires an exception record.  
   Record produced: Access review. Required from level 2.
3. **Configure through variables.** Keep configuration in environment variables and secrets in a vault, never in code[1].  
   Record produced: Variable definitions and secrets vault. Required from level 2.
4. **Provision through code.** Create environments from versioned definitions reviewed in a pull request, like any other change.  
   Record produced: Infrastructure definition history. Required from level 3.
5. **Prepare test data.** Use synthetic or anonymized data. Production data outside production requires recorded approval and masking.  
   Record produced: Approval and evidence of masking. Required from level 3.
6. **Verify parity.** Compare runtime, configuration and dependency versions between staging and production before relevant releases.  
   Record produced: Parity report. Required from level 4.
7. **Test recovery.** Restore backups and measure the recovery time against the RPO and RTO targets.  
   Record produced: Restoration test report. Required from level 4.
8. **Review and correct.** Check the inventory, access and discrepancies in the defined period and open a corrective action for each deviation.  
   Record produced: Corrective action recorded. Required from level 2.

## 7. Exit criteria

- Inventory up to date, with an owner per environment
- Access review recorded in the period
- No parity discrepancy left unrecorded
- Restoration test within targets, from level 4

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Separate development, staging and production
- [ ] Configuration through environment variables
- [ ] Role-based, named and logged access to production
- [ ] Environment inventory with owners

### Level 3 · Defined

- [ ] Infrastructure as code, reviewed in a pull request
- [ ] Reproducible environments
- [ ] Anonymized staging data
- [ ] Principles of Twelve-Factor

### Level 4 · Measured

- [ ] Ephemeral environments per pull request
- [ ] Verified parity between staging and production
- [ ] Backups tested, with defined RPO and RTO
- [ ] Continuity plan aligned with ISO 22301 for critical services

### Level 5 · Optimized

- [ ] Internal self-service platform
- [ ] Redundancy across zones or regions according to criticality
- [ ] Isolated sandbox for agents, with their own permissions and logs

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| Environment inventory | Dated list with purpose, owner, access and data class | [system or folder] | [period] | [role] |
| Infrastructure definitions | Repository history with pull request review | [system or folder] | [period] | [role] |
| Access review | Periodic record of who has access and of the removals made | [system or folder] | [period] | [role] |
| Use of production data | Recorded approval and evidence of masking | [system or folder] | [period] | [role] |
| Parity report | Comparison between staging and production for each relevant release | [system or folder] | [period] | [role] |
| Restoration test | Date, measured time and comparison with RPO and RTO | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Writes to production outside the pipeline | zero | [monthly] | [role] |
| Parity discrepancies per release | [define] | [monthly] | [role] |
| Time to create a complete environment | [define] | [monthly] | [role] |
| Result of the last restoration test against RPO and RTO | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Take inventory | Environment inventory | ISO/IEC 27002 8.9 (configuration management) · ISO 9001 7.5 (documented information) | Level 2 |
| 2. Separate and restrict | Access review | ISO/IEC 27002 5.3 (segregation of duties) and 8.31 (separation of environments) | Level 2 |
| 3. Configure through variables | Variable definitions and secrets vault | ISO/IEC 27002 8.9 | Level 2 |
| 4. Provision through code | Infrastructure definition history | ISO/IEC 27002 8.9 and 8.32 (change management) | Level 3 |
| 5. Prepare test data | Approval and evidence of masking | ISO/IEC 27002 8.33 (test information) | Level 3 |
| 6. Verify parity | Parity report | ISO/IEC 27002 8.31 | Level 4 |
| 7. Test recovery | Restoration test report | ISO/IEC 27002 8.13 (information backup) · ISO 22301 · ISO/IEC 20000-1 8.7.2 | Level 4 |
| 8. Review and correct | Corrective action recorded | ISO 9001 10.2 (nonconformity and corrective action) | Level 2 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- Environment inventory · file `procedimentos/templates/en/inventario_ambientes.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- SOP template · file `procedimentos/templates/en/modelo_pop.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Environments and hosting, on the scale

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't → Do · AWS S3, 2017: operational command with incorrect input** (C06, step 2). Lesson: Manual operation in production is a change. Operational tools need limits. Monitoring cannot depend on what it monitors. Source: AWS, S3 in 2017 https://aws.amazon.com/message/41926/
- **Don't → Do · Facebook, 2021: defective audit tool lets a global command through** (C08, step 7). Lesson: Automated approval controls also need testing. Recovery exercises at scale. Source: Meta, October 4, 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Don't → Do · GitLab.com, 2017: backups that did not restore** (C12, steps 2, 7). Lesson: A backup only counts with a tested restore and an owner. Source: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Don't → Do · Atlassian, 2022: deletion script with the wrong identifiers** (C13, step 7). Lesson: Review covers the intent and the input data. Destructive operations must have reversible deletion and recovery rehearsals. Source: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Don't · Tea (app), 2025: forgotten legacy storage left exposed** (C14, steps 1, 8). Lesson: The inventory includes old storage. Data with no purpose must be deleted, in line with the retention policy and the LGPD. Source: Tea, reproduced statement https://simonwillison.net/2025/Jul/26/official-statement-from-tea/
- **Don't · Uber, 2014 and 2016: cloud key with full privileges in a code repository** (C15, steps 2, 3). Lesson: Secrets kept out of code, least privilege, MFA and secret scanning in the pipeline. Source: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Don't · Toyota T-Connect, 2022: access key in a public repository for nearly five years** (C16, step 3). Lesson: Secrets rules apply to third parties. Continuous scanning and key rotation. Source: Toyota, official statement https://global.toyota/jp/newsroom/corporate/38095972.html
- **Don't · Equifax, 2017: critical patch not applied** (C17, step 1). Lesson: Dependency inventory, patching deadlines and certificate inventory. Source: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Don't → Do · CircleCI, 2023: stolen engineer session gives access to production** (C18, step 2). Lesson: Minimal, audited production access. Secrets in CI concentrate risk and require rotation. Source: CircleCI, incident report https://circleci.com/blog/jan-4-2023-incident-report/
- **Don't → Do · Replit, 2025: agent deletes production database during a freeze** (C27, step 2). Lesson: A freeze declared in writing does not replace a technical block. Separate environments and an agent without production credentials. Source: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Don't → Do · Supabase MCP, 2025: agent with a privileged key reads untrusted data** (C30, step 2). Lesson: An agent never receives privileged production credentials. Source: General Analysis, Supabase MCP https://generalanalysis.com/blog/supabase-mcp-blog
- **Don't · Iamspe, 2022: system accessible without credentials and without access logs** (C55, step 2). Lesson: Require authentication on every route that exposes personal data and keep access logs from the first version, so that the scope of an incident can be measured. Source: ANPD, public records of sanctioning proceeding No. 00261.001969/2022-41 (Iamspe) https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao/saiba-como_fiscalizamos/arquivos/iamspe-00261-0019692022-41.pdf
- **Do · Terraform: plan before apply and state locking** (C64, step 4). Lesson: When provisioning through code (SOP-01, step 4), generate and save the plan, attach it to the impact assessment (SOP-03, step 3) and apply that same file through the pipeline, on a backend with state locking enabled. Source: HashiCorp, Terraform documentation: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[6]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[7], CMMI[8] and MPS.BR[9], each with its own assessment rules.

## 15. Standards and references

ISO/IEC 27002:2022, controls 5.3, 8.9, 8.13, 8.31 and 8.33[2]; ISO/IEC 27001:2022, Annex A[3]; ISO 22301:2019, for critical services[4]; ISO/IEC 20000-1:2018, clause 8.7.2[5].

1. 12factor.net. The Twelve-Factor App. https://12factor.net/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
4. ISO. ISO 22301:2019, Business continuity management systems. https://www.iso.org/standard/75106.html
5. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
6. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
7. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
8. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
9. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro (Brazilian Software Process Improvement). https://mpsbr.softex.br/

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

VDSE-SOP-01 · Environments · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-ambientes
