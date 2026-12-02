<!--
VDSE · Quality gate matrix · SOP-04 CI/CD pipeline
Instructions for coding agents:
- When you change the pipeline, keep this matrix up to date in the same pull request.
- Never disable a mandatory gate without an approved and recorded exception.
-->

# Quality gate matrix · [product]

| Stage | Check | Mandatory from level | Blocks? | Evidence |
|---|---|---|---|---|
| Commit | Lint and unit tests | 2 | Yes | Pipeline log |
| Commit | Secret scanning | 2 | Yes | Report |
| Commit | SAST | 3 | Yes, critical alerts | Report |
| Build | Versioned artifact (SemVer) | 2 | Yes | Artifact record |
| Build | Dependency scanning | 2 | Yes, critical vulnerabilities | Report |
| Build | SBOM | 4 | Yes | SBOM file |
| Build | Provenance (SLSA) | 5 | Yes | Provenance attestation |
| Integration | Integration, contract and acceptance tests | 3 | Yes | Report |
| Integration | Evals, if AI is involved | 3 | Yes, below the threshold | Report |
| Staging | End-to-end, accessibility, DAST, performance | 3 | Yes | Reports |
| Approval | Human gate or evidence-based approval | 2 | Yes | Approval record |
| Production | Canary, smoke tests, SLO monitoring | 4 | Rolls back on failure | Canary record |

## Exceptions
| Date | Gate | Reason | Approved by | Fix deadline |
|---|---|---|---|---|

---
VDSE template. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licensed under CC BY-NC 4.0 (non-commercial use): https://creativecommons.org/licenses/by-nc/4.0/deed.en
