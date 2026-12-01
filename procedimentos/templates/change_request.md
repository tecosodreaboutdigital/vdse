<!--
VDSE · Solicitação de mudança (CR) · POP-03 Gestão de mudanças
Instruções para agentes de código:
- Preencha a partir do pull request, da spec e do inventário de serviços.
- Não classifique como padrão uma mudança que não esteja na lista de mudanças pré-aprovadas.
- Não registre aprovação: a aprovação é humana e nominal.
-->

# CR-[número] · [título curto]

| Campo | Valor |
|---|---|
| Solicitante | [nome e papel] |
| Data de abertura | [AAAA-MM-DD] |
| Serviço ou produto | [nome] |
| Classe | [padrão / normal / emergencial] |
| Item ligado | [backlog, incidente ou pull request] |

## Descrição e motivo
[O que muda e por quê]

## Avaliação de impacto e risco
- Serviços e integrações afetados: [lista]
- Dados afetados: [nenhum / quais]
- Usuários afetados: [quem e quantos]
- Risco: [baixo / médio / alto] · Justificativa: [texto]
- Janela de execução, se necessária: [data e horário]

## Plano de execução
[Passos, sempre pelo pipeline]

## Plano de reversão
- Mecanismo: [revert / feature flag / restauração]
- Critério objetivo para reverter: [ex.: taxa de erro acima do SLO por 5 min]
- Plano de rollback: [link]

## Aprovação
| Papel | Nome | Data | Decisão |
|---|---|---|---|
| Revisor ou responsável pelo serviço | | | |

## Resultado
- Executada em: [data e hora] · Versão: [x.y.z]
- Verificação: [smoke tests e indicadores]
- Resultado: [sucesso / revertida] · Post-mortem: [link, se houver falha]

---
Modelo do VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciado sob CC BY-NC 4.0 (uso não comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
