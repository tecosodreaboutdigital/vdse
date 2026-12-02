---
documento: VDSE-SOP-02
titulo: "Coding and review"
tipo: Standard Operating Procedure (SOP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: en
origem: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-codificacao
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.en
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-SOP-02 · Coding and review
Instructions for coding agents:
- Fill in the fields in brackets with the organization's data; do not invent names, deadlines or targets.
- Keep the traceability matrix consistent with the steps: each step produces a record.
- Do not cite a clause or control of a standard without checking the official source.
- Keep the credit and the CC BY-NC 4.0 license in the footer and state the changes made.
-->

# VDSE-SOP-02 · Coding and review

VDSE Standard Operating Procedure · Dimension 08 · Integration, delivery and release

> License [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en): may be copied, adapted and shared for non-commercial purposes, with credit to the author.

## Document control

| Field | Value |
|---|---|
| Code | VDSE-SOP-02 (replace with your organization's code) |
| Title | Coding and review |
| Process in the VDSE scale | Dimension 08 · Integration, delivery and release |
| VDSE template version | 1.4 |
| Version in the organization | [x.y] |
| Process owner | [name and role] |
| Declared maturity level | [2 \| 3 \| 4 \| 5] |
| Effective from | [YYYY-MM-DD] |
| Next review | [YYYY-MM-DD] |
| Classification | [internal use] |

## 1. Objective

Ensure that all code integrated into trunk follows the team's standards and has been reviewed by someone other than the author, with the review recorded on the development platform.

## 2. Scope

Product code, infrastructure as code, pipeline definitions and changes produced by coding agents.

## 3. Terms and definitions

- **AI agent.** A system based on a language model that plans and carries out actions with tools to achieve a goal, within defined limits.
- **Backlog.** A prioritized list of the work to be done. In VDSE, each item must be tied to a value hypothesis.
- **CR.** Change request: a formal record of a proposed change, with its reason, impact, risk, rollback plan and approval.
- **Evals.** Tests for AI systems: an input, a grading logic and a measure of success, run in a repeatable way.
- **Mutation testing.** A technique that deliberately changes the code and checks whether the test suite notices. It measures test effectiveness, not just coverage.
- **Spec.** A specification of a feature's expected behavior, with acceptance criteria. In VDSE, it is also context for agents.
- **Trunk-based development.** The practice of integrating small, frequent changes into a single main branch.

## 4. Roles and responsibilities

| Role | Who | Name in the organization |
|---|---|---|
| Performed by | Author of the change, a person or an agent under supervision | [name and role] |
| Approved by | Designated reviewer, other than the author; code owners in critical areas | [name and role] |
| Audited by | Quality | [name and role] |

## 5. Inputs

- Team coding guide
- Review checklist
- Spec with acceptance criteria
- Static analysis rules

## 6. Procedure

1. **Open a short-lived branch.** Create a short-lived branch from trunk, linked to a backlog item or to a CR[1].  
   Record produced: Branch linked to an item or CR. Required from level 3.
2. **Implement.** Follow the coding guide and the secure coding rules. Coding agents receive the guide and the spec as context.  
   Record produced: Commits attributed to the author. Required from level 2.
3. **Verify before the request.** Run lint, unit tests, static analysis and secret scanning.  
   Record produced: Lint, test and static analysis reports. Required from level 3.
4. **Open the pull request.** Use the VDSE template: objective, linked item, change class, risks, tests and evidence[2].  
   Record produced: Pull request completed with the template. Required from level 3.
5. **Review.** The reviewer applies the checklist and records comments and approval on the platform[3]. Agent-produced code requires human review.  
   Record produced: Comments and approval on the platform. Required from level 2.
6. **Resolve and approve.** The author responds to the comments. Branch protection blocks merges without approval and without green checks.  
   Record produced: Branch protection configuration. Required from level 3.
7. **Integrate.** Merge into trunk and delete the branch.  
   Record produced: Merge recorded on trunk. Required from level 2.

## 7. Exit criteria

- Approval recorded by someone other than the author
- Required checks green
- Backlog item or CR linked
- Branch deleted after the merge

## 8. Requirements by maturity level

Meet the requirements up to the team's declared level in this process. Those of the levels above form the improvement plan. Level 1 is the starting point and has no procedure.

### Level 2 · Managed

- [ ] Version control with code review
- [ ] Written review guide
- [ ] Secrets kept out of code
- [ ] Approval by someone other than the author before the merge

### Level 3 · Defined

- [ ] Trunk-based development, with short-lived branches
- [ ] Static analysis in the pipeline, with rules that cover the CWE Top 25
- [ ] Mandatory human review for agent code
- [ ] Organization-wide standard pull request template and branch protection

### Level 4 · Measured

- [ ] Code quality measures according to ISO/IEC 5055
- [ ] Mutation testing in critical modules
- [ ] Review time and pull request size tracked

### Level 5 · Optimized

- [ ] Tests and evals maintained with agent support, under review
- [ ] Coding guide rules checked automatically in the pipeline

## 9. Records and evidence

| Record | Content | Where it is kept | Retention | Owner |
|---|---|---|---|---|
| Commit history | Author, date and message of each change | [system or folder] | [period] | [role] |
| Pull request | Description following the template, comments, approval and checks | [system or folder] | [period] | [role] |
| Branch protection | Configuration that requires approval and checks before the merge | [system or folder] | [period] | [role] |
| Static analysis report | Alerts found and how they were handled | [system or folder] | [period] | [role] |

## 10. Indicators

| Indicator | Target | Frequency | Owner |
|---|---|---|---|
| Pull requests approved by someone other than the author | 100% | [monthly] | [role] |
| Time to first review | [define] | [monthly] | [role] |
| Average pull request size | [define] | [monthly] | [role] |
| Defects found in review compared with those that escaped to production | [define] | [monthly] | [role] |

## 11. Traceability matrix

| Step | Record produced | Standard and clause or control | From level |
|---|---|---|---|
| 1. Open a short-lived branch | Branch linked to an item or CR | ISO/IEC/IEEE 12207 6.3.5 (configuration management) | Level 3 |
| 2. Implement | Commits attributed to the author | ISO/IEC 27002 8.28 (secure coding) and 8.4 (access to source code) | Level 2 |
| 3. Verify before the request | Lint, test and static analysis reports | ISO/IEC 27002 8.28 · ISO/IEC/IEEE 12207 6.4.9 (verification) | Level 3 |
| 4. Open the pull request | Pull request completed with the template | ISO 9001 7.5 (documented information) | Level 3 |
| 5. Review | Comments and approval on the platform | ISO/IEC 27002 5.3 (segregation of duties) · ISO 9001 8.3.4 (design and development controls) | Level 2 |
| 6. Resolve and approve | Branch protection configuration | ISO/IEC 27002 8.4 and 8.32 | Level 3 |
| 7. Integrate | Merge recorded on trunk | ISO/IEC/IEEE 12207 6.4.7 (implementation) | Level 2 |

Clause titles are informal translations. The text of the standards is paid and should be checked in the official edition.

## 12. Related templates

- Pull request template · file `procedimentos/templates/en/pull_request_template.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Code review checklist · file `procedimentos/templates/en/checklist_revisao.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Definition of Done by level · file `procedimentos/templates/en/definition_of_done_por_nivel.md`, at https://vdse.aboutdigital.com.br/en/procedimentos.html#modelos
- Spec and ADR, in the Playbook

## 13. Related real cases

Public cases with checked sources, from the Dos & Don'ts section (https://vdse.aboutdigital.com.br/en/procedimentos.html#faca-evite). Pointing to the step that addresses a risk does not claim that the procedure would have changed the outcome.

- **Don't · Knight Capital, 2012: incorrect deployment reactivates an old function** (C01, step 5). Lesson: Always deploy through the pipeline and verify the result. Remove dead code. Give alerts an owner. Source: SEC, press release on Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Don't → Do · Google Cloud, 2025: new code without a feature flag and without error handling** (C05, step 5). Lesson: Deploy without exposing, and activate by flag. Validate globally replicated data. Source: Google Cloud, June 12, 2025 incident https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Don't → Do · Atlassian, 2022: deletion script with the wrong identifiers** (C13, step 5). Lesson: Review covers the intent and the input data. Destructive operations must have reversible deletion and recovery rehearsals. Source: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Don't → Do · Amazon Q extension for VS Code, 2025: malicious code in an official release** (C26, steps 5, 6). Lesson: CI tokens with minimal scope. Human confirmation for risky agent actions. Source: AWS, bulletin AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Don't · Gemini CLI, 2025: agent does not check the result of its own command** (C28, step 3). Lesson: The agent verifies each step (read after write), creates restore points and operates in an isolated area. Source: Gemini CLI, user report https://github.com/google-gemini/gemini-cli/issues/4586
- **Don't · Lovable, 2025: insufficient RLS in generated applications (CVE-2025-48757)** (C29, step 5). Lesson: Generated code goes through the same gates. In the review checklist: RLS enabled, restrictive policies and no privileged key on the client. Source: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Don't · Veracode, 2025: security of AI-generated code** (C31, step 5). Lesson: Mandatory SAST and human review for generated code. Source: Veracode, 2025 report https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Don't · Perry et al., 2023: AI assistants and overconfidence** (C32, step 5). Lesson: A sense of security does not serve as evidence. Source: Perry et al., CCS 2023 https://arxiv.org/abs/2211.03622
- **Do · Google: modern code review** (C41, steps 1, 4, 5). Source: Google Research, code review https://research.google/pubs/modern-code-review-a-case-study-at-google/
- **Do · Google: provenance verification at deployment (Binary Authorization for Borg)** (C43, step 6). Source: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg
- **Do · DORA, 2016 and 2017: trunk-based development and short-lived branches** (C52, steps 1, 7). Lesson: Keep few active branches and integrate into trunk at least once a day. Source: DORA, Capabilities: Trunk-based development https://dora.dev/capabilities/trunk-based-development/
- **Do · Vincent Driessen, 2020: the author of git-flow recommends a simpler workflow for continuous delivery** (C53, steps 1, 7). Lesson: Choose the branching model according to how the product is delivered and record that decision. Source: Vincent Driessen, A successful Git branching model (2020 note of reflection) https://nvie.com/posts/a-successful-git-branching-model/
- **Don't · Ministry of Health, 2022: vulnerability in a registration system and late notice to data subjects** (C54, steps 3, 5). Lesson: Test the access control of every system with personal data before publishing it, and keep a response procedure that notifies data subjects within the deadline and with the required content. Source: ANPD, Circuito Deliberativo 37/2025: Vote No. 47/2025/DIR-IM/CD (public version) https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2025/cd-37-2025-votos.pdf
- **Don't · Iamspe, 2022: system accessible without credentials and without access logs** (C55, steps 3, 5). Lesson: Require authentication on every route that exposes personal data and keep access logs from the first version, so that the scope of an incident can be measured. Source: ANPD, public records of sanctioning proceeding No. 00261.001969/2022-41 (Iamspe) https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao/saiba-como_fiscalizamos/arquivos/iamspe-00261-0019692022-41.pdf
- **Do · Netlify: Deploy Previews, rollback and locked deploys** (C63, step 5). Lesson: Review the change in the pull request's Deploy Preview (SOP-02, step 5) and, after a rollback in production (SOP-05, step 6), lock the published deploy so that the next push with auto publishing does not overwrite the restored version. Source: Netlify, documentation: Deploy Previews https://docs.netlify.com/deploy/deploy-types/deploy-previews/
- **Do · Azure DevOps: branch policies on pull requests** (C65, steps 4, 5, 6, 7). Lesson: On the main branch, configure minimum reviewers without self-approval, vote reset on every push, a required validation build and linked work items, so that review (SOP-02, steps 5 and 6) and change registration (SOP-03, step 1) are required before merging. Source: Microsoft Learn, Azure DevOps documentation: Set and manage branch policies https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies
- **Do · Codex CLI: sandbox and approval policy** (C66, steps 2, 3). Lesson: When implementing with the agent (SOP-02, step 2), keep the sandbox restricted to the working folder, the network off and approval enabled, and record any use of danger-full-access or --ask-for-approval never as an approved exception. Source: OpenAI, Codex documentation: Agent approvals & security https://learn.chatgpt.com/docs/agent-approvals-security
- **Do · Antigravity: agent permissions and terminal sandbox** (C67, step 2). Lesson: When implementing with the agent (SOP-02, step 2), declare deny rules for secrets and sensitive paths, keep commands in the sandbox and use the Request Review preset where the sandbox is not available. Source: Google Antigravity, documentation: Permissions https://antigravity.google/docs/permissions

## 14. Note on certification

The SOPs in VDSE help produce the evidence that audits and assessments require. They do not certify the company, do not guarantee compliance and are not equivalent to any level of ISO, CMMI or MPS.BR. Certification against standards such as ISO 9001 and ISO/IEC 27001 assesses the organization's management system and is granted by independent certification bodies (ISO itself does not perform certification)[8]. Process maturity is assessed by other models, such as the ISO/IEC 33000 family[9], CMMI[10] and MPS.BR[11], each with its own assessment rules.

## 15. Standards and references

ISO/IEC 27002:2022, controls 5.3, 8.4 and 8.28[4]; ISO 9001:2026, clause 8.3.4[5]; ISO/IEC/IEEE 12207:2026, processes 6.4.7 and 6.4.9[6]; CWE Top 25[7].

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
11. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro (Brazilian Software Process Improvement). https://mpsbr.softex.br/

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

VDSE-SOP-02 · Coding and review · VDSE template 1.4, December 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.en. It may be copied, adapted and shared for non-commercial purposes, with credit to the author, a link to the license and an indication of the changes. For commercial use, contact the author.
Source: https://vdse.aboutdigital.com.br/en/procedimentos.html#pop-codificacao
