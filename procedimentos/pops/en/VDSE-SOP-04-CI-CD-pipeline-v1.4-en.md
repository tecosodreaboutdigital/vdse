---
documento: VDSE-SOP-04
titulo: "CI/CD pipeline"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-pipeline
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-04 · CI/CD pipeline
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-04 · CI/CD pipeline

VDSE Standard Operating Procedure · Dimension 08 · Integration, delivery and release

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-04 (replace with your organization's code) |
| Title | CI/CD pipeline |
| Process in the VDSE scale | Dimension 08 · Integration, delivery and release |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Ensure that every artifact that reaches production is built, verified and traced by an automated pipeline, with quality gates proportional to the maturity level.

## 2. Scope

Integration and delivery pipelines for all products, including infrastructure as code and AI components.

## 3. Terms and definitions

- **CI/CD.** Continuous integration and delivery: each change is integrated, tested and prepared for production automatically.
- **Gate.** A decision point at the end of each stage: proceed, pivot or stop, based on the evidence produced.
- **Lead time.** The time between the start of an item and its delivery. In VDSE, it is measured from request to production; in the DORA metrics, from commit to production.
- **Provenance.** A verifiable record of how, where and from which sources an artifact was built.
- **Quality gate.** An automated check in the pipeline that stops a change from moving forward if a quality criterion is not met.
- **SAST and DAST.** SAST analyzes source code without running it; DAST tests the running application from the outside in.
- **SBOM.** Software Bill of Materials. An inventory of a piece of software's components and dependencies.
- **SemVer.** Semantic versioning in the major.minor.patch format, which signals the compatibility of each version.
- **SLSA.** Supply-chain Levels for Software Artifacts. A framework of levels to protect the software supply chain.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | Engineering or platform team, which maintains the pipeline | [name and role] |
| Approved by | Tech lead for pipeline changes; security for security rules | [name and role] |
| Audited by | Quality | [name and role] |

## 5. Inputs

- Quality gate matrix by level
- Playbook test strategy
- Security and dependency rules
- Record retention policy

## 6. Procedure

1. **Define the pipeline as code.** Version and review the pipeline definition like any other change.  
   Record produced: Versioned definition. Required from level 3.
2. **Commit.** Run lint, unit tests, SAST and secret scanning.  
   Record produced: Lint, test and SAST reports. Required from level 2.
3. **Build.** Produce an immutable artifact, with a semantic version[1], dependency scanning and SBOM[2].  
   Record produced: Versioned artifact, SBOM and dependency scan. Required from level 2.
4. **Integration.** Run integration, contract and acceptance tests and, where AI is involved, the evals.  
   Record produced: Test and eval reports. Required from level 3.
5. **Staging.** Deploy the same artifact and run end-to-end, accessibility, DAST and performance tests.  
   Record produced: End-to-end, DAST and performance reports. Required from level 3.
6. **Approval.** Record the human gate or the evidence-based automatic approval, according to the change class in SOP-03.  
   Record produced: Gate or automatic approval record. Required from level 3.
7. **Production.** Deploy with canary, smoke tests and SLO monitoring[3].  
   Record produced: Canary and smoke test record. Required from level 4.
8. **Retain the evidence.** Retain logs, reports and provenance of the artifact for the period defined in the policy.  
   Record produced: Logs and provenance retained. Required from level 3.

## 7. Exit criteria

- All quality gates green, or an approved and recorded exception
- Artifact traceable to the commit and the CR
- Evidence retained according to the policy

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Automated build
- [ ] Semantic versioning
- [ ] Dependency scanning
- [ ] Unit tests in critical modules

### Level 3 · Defined

- [ ] CI/CD with quality gates
- [ ] Static code analysis in the pipeline
- [ ] Automated acceptance, integration and contract tests
- [ ] Automated DAST in staging
- [ ] Pipeline defined as code and logs retained

### Level 4 · Measured

- [ ] SBOM per release and Scorecard on dependencies
- [ ] Feature flags and canary
- [ ] DORA metrics tracked
- [ ] Flaky test management

### Level 5 · Optimized

- [ ] Supply chain with SLSA
- [ ] Continuous delivery to production, with evidence-based approval
- [ ] Provenance signed by a hosted build platform, SLSA Build L2 or higher

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| Pipeline definition | Versioned file with review history | [system or folder] | [period] | [role] |
| Runs | Log of each run with commit, version and the result of each gate | [system or folder] | [period] | [role] |
| Test and security reports | Results of tests, SAST, DAST and dependency checks | [system or folder] | [period] | [role] |
| SBOM and provenance | Component inventory and record of how the artifact was built[4] | [system or folder] | [period] | [role] |
| Exceptions | Quality gate bypassed with approval, reason and deadline | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Lead time for changes | [define] | [monthly] | [role] |
| Deployment frequency[5] | [define] | [monthly] | [role] |
| Green runs on the first attempt | [define] | [monthly] | [role] |
| Pipeline duration | [define] | [monthly] | [role] |
| Flaky tests | [define] | [monthly] | [role] |
| Open critical vulnerabilities | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Define the pipeline as code | Versioned definition | ISO/IEC 27002 8.32 · ISO/IEC/IEEE 12207 6.3.5 | Level 3 |
| 2. Commit | Lint, test and SAST reports | ISO/IEC 27002 8.28 and 8.25 (secure development life cycle) | Level 2 |
| 3. Build | Versioned artifact, SBOM and dependency scan | ISO/IEC 27002 8.8 (technical vulnerabilities) · SLSA | Level 2 |
| 4. Integration | Test and eval reports | ISO/IEC/IEEE 12207 6.4.8 (integration) and 6.4.9 (verification) | Level 3 |
| 5. Staging | End-to-end, DAST and performance reports | ISO/IEC 27002 8.29 (security testing) | Level 3 |
| 6. Approval | Gate or automatic approval record | ISO 9001 8.6 (release of products and services) | Level 3 |
| 7. Production | Canary and smoke test record | ISO 9001 8.6 · ISO/IEC/IEEE 12207 6.4.10 (transition) | Level 4 |
| 8. Retain the evidence | Logs and provenance retained | ISO 9001 7.5 · SLSA | Level 3 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- Quality gate matrix · file `procedimentos/templates/en/matriz_quality_gates.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Definition of Done by level · file `procedimentos/templates/en/definition_of_done_por_nivel.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Test strategy, in the Playbook

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't · Knight Capital, 2012: incorrect deployment reactivates an old function** (C01, step 7). Lesson: Always deploy through the pipeline and verify the result. Remove dead code. Give alerts an owner. Source: SEC, press release on Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Don't → Do · CrowdStrike, 2024: configuration content without gradual rollout** (C02, step 5). Lesson: Configuration and content are changes: testing, risk classification and gradual expansion. Source: CrowdStrike, remediation hub https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Don't → Do · Cloudflare, 2019: rule deployed globally without gradual rollout** (C03, step 4). Lesson: Changes that are "fast by nature" also follow a gradual path, with an explicit emergency exception. Source: Cloudflare, July 2, 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Don't → Do · Cloudflare, 2025: permission change generates an invalid configuration file** (C04, steps 4, 5). Lesson: A permission or data change is a production change. Automatically generated artifacts need validation before they propagate. Source: Cloudflare, November 18, 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Don't → Do · Google Cloud, 2025: new code without a feature flag and without error handling** (C05, step 5). Lesson: Deploy without exposing, and activate by flag. Validate globally replicated data. Source: Google Cloud, June 12, 2025 incident https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Don't · Healthcare.gov, 2013: launch without verifying performance requirements** (C11, step 6). Lesson: Gates with objective criteria and load tests as evidence before launch. Source: GAO-14-694, Healthcare.gov https://www.gao.gov/products/gao-14-694
- **Don't · Uber, 2014 and 2016: cloud key with full privileges in a code repository** (C15, step 2). Lesson: Secrets kept out of code, least privilege, MFA and secret scanning in the pipeline. Source: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Don't · Equifax, 2017: critical patch not applied** (C17, steps 3, 4). Lesson: Dependency inventory, patching deadlines and certificate inventory. Source: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Don't → Do · CircleCI, 2023: stolen engineer session gives access to production** (C18, step 8). Lesson: Minimal, audited production access. Secrets in CI concentrate risk and require rotation. Source: CircleCI, incident report https://circleci.com/blog/jan-4-2023-incident-report/
- **Don't · SolarWinds, 2020: implant on the build server** (C20, steps 3, 8). Lesson: Isolated, reproducible builds with verifiable provenance. Source: CrowdStrike, SUNSPOT https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/
- **Don't → Do · Codecov, 2021: tampered upload script** (C21, steps 3, 4). Lesson: Verify the integrity of everything the pipeline downloads and runs. Source: Codecov, security update https://about.codecov.io/security-update/
- **Don't · xz utils, 2024: backdoor in published versions** (C22, steps 3, 4). Lesson: Dependency inventory (SBOM), pinned versions and monitoring of advisories. Source: CISA, xz utils https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094
- **Don't · tj-actions/changed-files, 2025: compromised third-party GitHub Action** (C23, steps 1, 3). Lesson: Review workflow permissions and treat logs as sensitive data. Pinning third-party actions to a commit hash is the practice in the GitHub hardening guide cited by CISA. Source: CISA, tj-actions and reviewdog https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction
- **Don't · Shai-Hulud, 2025: worm in the npm ecosystem** (C24, steps 3, 4). Lesson: Dependency review, pinned versions and strong MFA on publishing accounts. Source: CISA, npm and Shai-Hulud https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem
- **Don't · Nx "s1ngularity", 2025: vulnerable workflow and AI CLIs turned against the developer** (C25, step 1). Lesson: A CI workflow is production code. AI agents do not run with broad permissions on machines that hold secrets. Source: Nx, official security advisory https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c
- **Don't → Do · Amazon Q extension for VS Code, 2025: malicious code in an official release** (C26, step 1). Lesson: CI tokens with minimal scope. Human confirmation for risky agent actions. Source: AWS, bulletin AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Don't · Lovable, 2025: insufficient RLS in generated applications (CVE-2025-48757)** (C29, step 4). Lesson: Generated code goes through the same gates. In the review checklist: RLS enabled, restrictive policies and no privileged key on the client. Source: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Don't · Veracode, 2025: security of AI-generated code** (C31, step 4). Lesson: Mandatory SAST and human review for generated code. Source: Veracode, 2025 report https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Do · Amazon: safe deployments without manual intervention** (C39, steps 1, 2, 3, 4, 5, 6, 7). Source: AWS Builder Center, safe deployments https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Do · Google: provenance verification at deployment (Binary Authorization for Borg)** (C43, steps 7, 8). Source: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg
- **Do · npm and GitHub, 2023: signed package provenance** (C44, step 8). Source: GitHub, npm package provenance https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/
- **Do · DORA, 2016 and 2017: trunk-based development and short-lived branches** (C52, steps 2, 4). Lesson: Keep few active branches and integrate into trunk at least once a day. Source: DORA, Capabilities: Trunk-based development https://dora.dev/capabilities/trunk-based-development/
- **Don't · Rite Aid, 2021: vaccine scheduling inaccessible to screen readers and keyboards** (C57, steps 4, 5). Lesson: Put accessibility checks in the pipeline and block publication of a critical flow with a known barrier. Source: DOJ, ADA agreement with Rite Aid (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Do · Governo Digital, 2016: accessibility required and verified when contracting web development** (C61, steps 4, 5, 8). Lesson: Make accessibility an acceptance criterion, with automated verification on delivery and a human-reviewed sample for what the tool cannot reach. Source: Governo Digital, Boas Práticas para Acessibilidade Digital na Contratação de Desenvolvimento WEB (v1.0, 2016) https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/acessibilidade-digital/Cartilhaversao1.0.pdf
- **Do · Vercel: preview deployments and Instant Rollback** (C62, step 5). Lesson: Before deploying (SOP-05, step 4), check the version in a preview or in a production deployment not yet promoted, and identify the previous deployment that Instant Rollback will return to in step 6. Source: Vercel, documentation: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[9]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[10], CMMI[11] and MPS.BR[12], each with its own assessment rules.

## 15. Standards and references

ISO/IEC 27002:2022, controls 8.8, 8.25, 8.28 and 8.29[6]; ISO 9001:2026, clause 8.6[7]; ISO/IEC/IEEE 12207:2026, processes 6.4.8 and 6.4.9[8]; SLSA v1.2[4].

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
12. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro (Brazilian Software Process Improvement). https://mpsbr.softex.br/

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

VDSE-SOP-04 · CI/CD pipeline · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-pipeline
