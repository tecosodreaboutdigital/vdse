<!--
VDSE · Code review checklist · SOP-02 Coding and review
Instructions for coding agents:
- Use this checklist for a first pass and mark each item as ok, needs changes or not applicable.
- Your review does not replace human approval.
-->

# Review checklist · PR [number]

## Purpose
- [ ] The pull request resolves the linked item and nothing beyond it
- [ ] The spec's acceptance criteria are met

## Code
- [ ] Follows the team's coding guide
- [ ] Readable names, functions and modules
- [ ] No dead or duplicated code without a reason

## Tests
- [ ] New or changed tests cover the changed behavior
- [ ] Error and edge cases tested

## Security and privacy
- [ ] Inputs validated and outputs handled
- [ ] No secrets, keys or personal data in the code
- [ ] New dependencies justified and free of critical vulnerabilities

## Operations
- [ ] Logs and metrics suited to the change
- [ ] Rollback possible and described in the pull request

## Reviewer decision
[approve / request changes] · Comments: [text]

---
VDSE template. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licensed under CC BY-NC 4.0 (non-commercial use): https://creativecommons.org/licenses/by-nc/4.0/deed.en
