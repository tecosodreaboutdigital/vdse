# Modelos dos Procedimentos do VDSE

Modelos em Markdown que acompanham a parte Procedimentos do VDSE (versão 1.4). Cada arquivo começa com um comentário HTML de instruções para agentes de código; o comentário não aparece na renderização do Markdown e pode ser usado como contexto pelo harness MEDIR.

| Arquivo | Modelo | Procedimento | Quando usar |
|---|---|---|---|
| `.github/pull_request_template.md` | Modelo de pull request | POP-02 | Em todo pull request. No GitHub, salve em .github/pull_request_template.md para que o texto apareça ao abrir o pedido. |
| `procedimentos/templates/change_request.md` | Solicitação de mudança (CR) | POP-03 | Em mudanças normais e emergenciais. Mudanças padrão podem usar o próprio pull request como registro. |
| `procedimentos/templates/checklist_revisao.md` | Checklist de revisão de código | POP-02 | Na revisão de todo pull request, por pessoa diferente do autor. Serve também como contexto para agentes que fazem uma primeira revisão. |
| `procedimentos/templates/definition_of_done_por_nivel.md` | Definition of Done por nível | POP-02 a POP-06 | Para definir, no nível de maturidade da equipe, o que precisa estar pronto antes de uma mudança ir a produção. Complementa os critérios por etapa do Playbook. |
| `procedimentos/templates/matriz_quality_gates.md` | Matriz de quality gates | POP-04 | Ao configurar ou revisar o pipeline. A matriz mostra o que cada estágio verifica e a partir de qual nível a verificação é obrigatória. |
| `procedimentos/templates/plano_rollback.md` | Plano de rollback | POP-03 e POP-05 | Em toda mudança normal ou emergencial e em todo release. Revise o plano antes da implantação e ensaie em homologação a partir do nível 3. |
| `procedimentos/templates/inventario_ambientes.md` | Inventário de ambientes | POP-01 | Ao criar, alterar ou desativar um ambiente, e na revisão periódica de acessos. |
| `procedimentos/templates/modelo_pop.md` | Modelo de POP | Todos | Para adaptar um dos seis POPs à realidade da empresa ou escrever um procedimento novo no mesmo formato. |

O arquivo `.github/pull_request_template.md` fica nesse caminho porque o GitHub o carrega automaticamente ao abrir um pull request. Os demais ficam em `procedimentos/templates/`.

Os modelos complementam os seis modelos do Playbook (hipótese de valor, registro de gate, spec, ADR, caso de eval e post-mortem), que não se repetem aqui.

## Licença

© 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.

Os arquivos desta pasta, como toda a parte Procedimentos do VDSE (página, POPs e modelos), são licenciados sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Podem ser copiados, adaptados e compartilhados para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor. O Framework, o Playbook e a Escala de maturidade mantêm todos os direitos reservados.
