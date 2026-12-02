---
documento: VDSE-POP-06
titulo: "Fluxo upstream e downstream"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-fluxo
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-06 · Fluxo upstream e downstream
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-06 · Fluxo upstream e downstream

Procedimento Operacional Padrão do VDSE · Dimensão 08 · Integração, entrega e release, com as dimensões 10 e 12

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-06 (substitua pelo código da sua organização) |
| Título | Fluxo upstream e downstream |
| Processo na escala VDSE | Dimensão 08 · Integração, entrega e release, com as dimensões 10 e 12 |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Tornar visível e medir o fluxo de trabalho do pedido à operação, limitando o trabalho em andamento para reduzir filas, lead time e variabilidade.

## 2. Escopo

O upstream, que vai da descoberta à priorização, e o downstream, que vai da integração à operação, de cada produto. Este POP liga o ciclo de seis etapas do Framework às métricas DORA da dimensão 08.

## 3. Termos e definições

- **Upstream e downstream.** No fluxo de valor, upstream é o que vem antes do código (descoberta, especificação, priorização) e downstream é o que vem depois (integração, entrega, operação).
- **WIP.** Work in progress, ou trabalho em andamento: quantidade de itens iniciados e ainda não concluídos.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Equipe de produto | [nome e cargo] |
| Aprova | Product owner, que define a prioridade | [nome e cargo] |
| Audita | Qualidade ou escritório de projetos | [nome e cargo] |

## 5. Entradas

- Etapas do ciclo VDSE, de Descobrir a Aprender
- Backlog priorizado
- Capacidade da equipe
- Métricas DORA disponíveis

## 6. Procedimento

1. **Mapear o fluxo.** Representar as etapas do ciclo como colunas visíveis, do pedido à produção.  
   Registro gerado: Quadro de fluxo. Exigido a partir do nível 3.
2. **Limitar o trabalho em andamento.** Definir limite de WIP por coluna conforme a capacidade[1].  
   Registro gerado: Limites registrados no quadro. Exigido a partir do nível 3.
3. **Puxar o trabalho.** Iniciar um item somente quando houver espaço na coluna e marcar itens bloqueados.  
   Registro gerado: Histórico de movimentação. Exigido a partir do nível 3.
4. **Registrar datas.** Registrar início e fim de cada item em cada etapa.  
   Registro gerado: Datas por item. Exigido a partir do nível 2.
5. **Medir.** Calcular lead time e variabilidade do pedido à produção e as métricas DORA no downstream[2].  
   Registro gerado: Relatório de métricas. Exigido a partir do nível 4.
6. **Analisar a restrição.** Discutir filas e gargalos na retrospectiva e agir sobre a restrição principal.  
   Registro gerado: Ata de retrospectiva. Exigido a partir do nível 3.
7. **Ajustar limites.** Reduzir os limites quando forem cumpridos com folga.  
   Registro gerado: Histórico de limites. Exigido a partir do nível 4.

## 7. Critérios de saída

- Quadro de fluxo atualizado
- Lead time e variabilidade calculados no período
- Ações de melhoria com responsável e prazo

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Backlog único
- [ ] Datas de início e fim registradas por item

### Nível 3 · Definido

- [ ] Gates registrados
- [ ] Fluxo visível do pedido à produção, com limites de WIP por etapa

### Nível 4 · Medido

- [ ] Métricas DORA acompanhadas
- [ ] Lead time e variabilidade medidos de ponta a ponta

### Nível 5 · Otimizado

- [ ] Decisões de portfólio alimentadas por evidência contínua
- [ ] Experimentos de melhoria do fluxo com resultado registrado

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| Quadro de fluxo | Histórico de itens, colunas e limites | [sistema ou pasta] | [prazo] | [papel] |
| Datas por item | Início e fim em cada etapa | [sistema ou pasta] | [prazo] | [papel] |
| Relatório de métricas | Lead time, variabilidade, throughput e DORA no período | [sistema ou pasta] | [prazo] | [papel] |
| Atas de retrospectiva | Restrição analisada e ações definidas | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Lead time do pedido à produção e sua variabilidade | [definir] | [mensal] | [papel] |
| Throughput por período | [definir] | [mensal] | [papel] |
| WIP médio por etapa | [definir] | [mensal] | [papel] |
| Tempo de bloqueio | [definir] | [mensal] | [papel] |
| As cinco métricas DORA | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Mapear o fluxo | Quadro de fluxo | ISO/IEC/IEEE 12207 6.3.2 (avaliação e controle do projeto) | Nível 3 |
| 2. Limitar o trabalho em andamento | Limites registrados no quadro | ISO/IEC/IEEE 12207 6.3.2 | Nível 3 |
| 3. Puxar o trabalho | Histórico de movimentação | ISO/IEC/IEEE 12207 6.3.2 | Nível 3 |
| 4. Registrar datas | Datas por item | ISO 9001 9.1 (monitoramento, medição, análise e avaliação) | Nível 2 |
| 5. Medir | Relatório de métricas | ISO/IEC/IEEE 12207 6.3.7 (medição) · ISO 9001 9.1 | Nível 4 |
| 6. Analisar a restrição | Ata de retrospectiva | ISO 9001 10.2 | Nível 3 |
| 7. Ajustar limites | Histórico de limites | ISO 9001 10.1 (melhoria contínua) | Nível 4 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Modelo de POP · arquivo `procedimentos/templates/modelo_pop.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Definition of Done por nível · arquivo `procedimentos/templates/definition_of_done_por_nivel.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite · METR, 2025: percepção de ganho diferente do ganho medido** (C33, passo 5). Lição: Medir com linha de base no lugar de confiar na impressão. Fonte: METR, 2025 https://arxiv.org/abs/2507.09089
- **Faça · BBC Worldwide, 2012: limites de WIP a partir da restrição e lead time medido** (C45, passos 1, 2, 3, 4, 5, 6, 7). Lição: Derive o limite de WIP da etapa que é restrição e meça o lead time com início e fim definidos. Fonte: Middleton e Joyce, IEEE Transactions on Engineering Management, 2012 (versão revisada por pares no repositório da Queen's University Belfast) https://pureadmin.qub.ac.uk/ws/files/724967/Lean%20Software%20Management%20BBC%20Worldwide%20Case%20Study%20Feb%202011.pdf
- **Faça · Siemens Health Services, 2014: fluxo contínuo com limite de WIP no lugar de velocidade** (C46, passos 2, 3, 4, 5, 6). Lição: Limite o trabalho em andamento e acompanhe percentis do tempo de ciclo para tornar a entrega previsível. Fonte: Siemens Health Services (Bennet Vallet), InfoQ, Kanban at Scale https://www.infoq.com/articles/kanban-siemens-health-services
- **Faça · DORA: limites de trabalho em andamento e variabilidade do lead time** (C47, passos 1, 2, 3, 5, 6, 7). Lição: Use o limite de WIP para expor obstáculos e acompanhe a média e a variabilidade do lead time. Fonte: DORA, Capabilities: Work in process limits https://dora.dev/capabilities/wip-limits/
- **Evite → Faça · Banco Central do Brasil, 2025: MED 2.0 rastreia recursos além da primeira conta** (C60, passos 5, 6). Lição: Meça a efetividade de cada mecanismo em produção e ajuste o desenho quando os dados mostrarem onde ele deixa de alcançar o problema. Fonte: Banco Central do Brasil, Voto 105/2025-BCB (MED e chaves Pix) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[5]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[6], o CMMI[7] e o MPS.BR[8], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO 9001:2026, cláusula 9.1[3]; ISO/IEC/IEEE 12207:2026, processos 6.3.2 e 6.3.7[4]; DORA[2].

1. DORA. Work in process limits. https://dora.dev/capabilities/wip-limits/
2. DORA. DORA’s software delivery performance metrics. https://dora.dev/guides/dora-metrics/
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
5. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
6. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
7. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
8. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

## 16. Histórico de revisões

| Versão | Data | Descrição da mudança | Responsável |
|---|---|---|---|
| VDSE 1.4 | 2026-12-01 | Modelo publicado pelo VDSE. | Fernando “Teco” Sodré · About Digital Inovação em Negócios |
| [1.0] | [AAAA-MM-DD] | [Adaptação para a organização] | [nome] |

## 17. Aprovação

| Papel | Nome | Assinatura | Data |
|---|---|---|---|
| Elaborado por |  |  |  |
| Revisado por |  |  |  |
| Aprovado por |  |  |  |

---

VDSE-POP-06 · Fluxo upstream e downstream · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-fluxo
