<!--
VDSE · Matriz de quality gates · POP-04 Pipeline de CI/CD
Instruções para agentes de código:
- Ao alterar o pipeline, mantenha esta matriz atualizada no mesmo pull request.
- Nunca desative um gate obrigatório sem exceção aprovada e registrada.
-->

# Matriz de quality gates · [produto]

| Estágio | Verificação | Obrigatória a partir do nível | Bloqueia? | Evidência |
|---|---|---|---|---|
| Commit | Lint e testes de unidade | 2 | Sim | Log do pipeline |
| Commit | Varredura de segredos | 2 | Sim | Relatório |
| Commit | SAST | 3 | Sim, alertas críticos | Relatório |
| Build | Artefato versionado (SemVer) | 2 | Sim | Registro do artefato |
| Build | Varredura de dependências | 2 | Sim, vulnerabilidades críticas | Relatório |
| Build | SBOM | 4 | Sim | Arquivo SBOM |
| Build | Proveniência (SLSA) | 5 | Sim | Atestado de proveniência |
| Integração | Testes de integração, contrato e aceite | 3 | Sim | Relatório |
| Integração | Evals, se houver IA | 3 | Sim, abaixo do limiar | Relatório |
| Homologação | End-to-end, acessibilidade, DAST, performance | 3 | Sim | Relatórios |
| Aprovação | Gate humano ou aprovação por evidência | 2 | Sim | Registro de aprovação |
| Produção | Canário, smoke tests, monitoramento de SLO | 4 | Reverte se falhar | Registro do canário |

## Exceções
| Data | Gate | Motivo | Aprovado por | Prazo para corrigir |
|---|---|---|---|---|

---
Modelo do VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciado sob CC BY-NC 4.0 (uso não comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
