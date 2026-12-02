<!--
VDSE · Rollback plan · SOP-03 and SOP-05
Instructions for coding agents:
- Describe executable steps, in order, with commands or links to the pipeline.
- If the change alters data or schema, describe how to restore the previous state.
-->

# Rollback plan · [CR or release]

| Field | Value |
|---|---|
| Current version | [x.y.z] |
| Version to restore | [x.y.z] |
| Owner | [name] |
| Maximum time to roll back | [minutes] |

## Objective criterion for rolling back
[E.g., error rate above the SLO for 5 minutes, or a failed smoke test]

## Mechanism
- [ ] Turn off feature flag: [name]
- [ ] Redeploy the previous version through the pipeline
- [ ] Restore data or schema: [procedure]

## Steps
1. [step]
2. [step]
3. Check smoke tests and indicators after the rollback

## Rehearsal
- Date of the rehearsal in staging: [YYYY-MM-DD] · Result: [ok / adjustments]

## Communication
[Who to notify and through which channel]

---
VDSE template. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licensed under CC BY-NC 4.0 (non-commercial use): https://creativecommons.org/licenses/by-nc/4.0/deed.en
