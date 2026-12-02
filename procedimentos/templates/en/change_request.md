<!--
VDSE · Change request (CR) · SOP-03 Change management
Instructions for coding agents:
- Fill in from the pull request, the spec and the service inventory.
- Do not classify a change as standard unless it is on the list of pre-approved changes.
- Do not record approval: approval is human and named.
-->

# CR-[number] · [short title]

| Field | Value |
|---|---|
| Requester | [name and role] |
| Date opened | [YYYY-MM-DD] |
| Service or product | [name] |
| Class | [standard / normal / emergency] |
| Linked item | [backlog, incident or pull request] |

## Description and reason
[What changes and why]

## Impact and risk assessment
- Services and integrations affected: [list]
- Data affected: [none / which]
- Users affected: [who and how many]
- Risk: [low / medium / high] · Rationale: [text]
- Execution window, if needed: [date and time]

## Execution plan
[Steps, always through the pipeline]

## Rollback plan
- Mechanism: [revert / feature flag / restore]
- Objective criterion for rolling back: [e.g., error rate above the SLO for 5 min]
- Rollback plan: [link]

## Approval
| Role | Name | Date | Decision |
|---|---|---|---|
| Reviewer or service owner | | | |

## Result
- Executed on: [date and time] · Version: [x.y.z]
- Verification: [smoke tests and indicators]
- Result: [success / rolled back] · Post-mortem: [link, if it failed]

---
VDSE template. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licensed under CC BY-NC 4.0 (non-commercial use): https://creativecommons.org/licenses/by-nc/4.0/deed.en
