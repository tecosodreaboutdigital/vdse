<!--
VDSE · Environment inventory · SOP-01 Environments
Instructions for coding agents:
- Update this inventory in the same pull request that creates or changes an environment.
- Never record secrets, passwords or keys in this file.
-->

# Environment inventory · [product] · reviewed on [YYYY-MM-DD]

| Environment | Purpose | Owner | Who has access | Data class | Created through code? | Last access review |
|---|---|---|---|---|---|---|
| Development | Build and test changes | | Engineering, quality, sandboxed agents | Synthetic or anonymized | | |
| Staging | Validate the release candidate | | Quality, product, invited users | Anonymized | | |
| Production | Serve real customers | | Operations, minimal and named access | Real and protected | | |

## Parity between staging and production
| Item | Staging | Production | Discrepancy recorded? |
|---|---|---|---|
| Runtime | | | |
| Configuration | | | |
| Dependencies | | | |

## Recovery
- RPO: [value] · RTO: [value] · Last restoration test: [date and result]

---
VDSE template. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licensed under CC BY-NC 4.0 (non-commercial use): https://creativecommons.org/licenses/by-nc/4.0/deed.en
