---
documento: VDSE-POP-03
titulo: "Gestão de mudanças"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-mudancas
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-03 · Gestão de mudanças
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-03 · Gestão de mudanças

Procedimento Operacional Padrão do VDSE · Dimensão 08 · Integração, entrega e release

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-03 (substitua pelo código da sua organização) |
| Título | Gestão de mudanças |
| Processo na escala VDSE | Dimensão 08 · Integração, entrega e release |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Garantir que toda mudança em produção seja registrada, classificada, avaliada quanto a impacto e risco, aprovada por quem tem autoridade e reversível.

## 2. Escopo

Mudanças de código, configuração, infraestrutura, dados e modelos de IA que afetam produção, inclusive mudanças emergenciais.

## 3. Termos e definições

- **Comitê de mudanças.** Grupo que avalia ou coordena mudanças entre equipes, também chamado de CAB, change advisory board.
- **DORA.** DevOps Research and Assessment. Programa de pesquisa, hoje no Google Cloud, que define as métricas de desempenho de entrega de software.
- **Feature flag.** Chave que liga ou desliga uma funcionalidade em produção sem novo deploy, permitindo liberação gradual e reversão rápida.
- **Post-mortem.** Análise sem culpados de um incidente: o que aconteceu, por que aconteceu e quais ações evitam a repetição.
- **Rollback.** Reversão para uma versão ou configuração anterior, conhecida e estável.
- **SLO.** Service Level Objective. Meta de confiabilidade de um serviço, como disponibilidade ou latência.
- **Smoke test.** Verificação rápida do essencial logo após um deploy, para confirmar que o sistema está de pé.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Equipe responsável pelo serviço, a partir da CR aberta pelo solicitante | [nome e cargo] |
| Aprova | Revisor par nas mudanças de baixo risco; responsável pelo serviço nas de alto risco. O comitê de mudanças coordena mudanças entre equipes | [nome e cargo] |
| Audita | Qualidade ou auditoria interna | [nome e cargo] |

## 5. Entradas

- Classes de mudança e critérios de risco publicados
- Pull request ou CR
- Plano de rollback
- Calendário de mudanças, quando houver dependência entre equipes

## 6. Procedimento

1. **Registrar.** Abrir a CR, ou usar o próprio pull request como registro, com descrição, motivo e item ligado.  
   Registro gerado: CR ou pull request. Exigido a partir do nível 2.
2. **Classificar.** Enquadrar a mudança como padrão (pré-aprovada, de baixo risco e repetível), normal ou emergencial, segundo critérios publicados.  
   Registro gerado: Classe registrada na CR. Exigido a partir do nível 3.
3. **Avaliar impacto e risco.** Indicar serviços, dados, usuários, segurança e dependências afetados e, se necessário, a janela de execução.  
   Registro gerado: Avaliação de risco. Exigido a partir do nível 3.
4. **Planejar a reversão.** Definir rollback testado ou desativação por feature flag, com critério objetivo para reverter.  
   Registro gerado: Plano de rollback. Exigido a partir do nível 3.
5. **Aprovar.** Registrar a aprovação por pessoa com autoridade e diferente de quem executa. A pesquisa DORA indica que a revisão por pares registrada na plataforma atende à segregação de funções e que aprovações externas pesadas tendem a atrasar a entrega, sem evidência de que reduzam a taxa de falhas[1].  
   Registro gerado: Aprovação nominal registrada. Exigido a partir do nível 2.
6. **Executar pelo pipeline.** Implantar somente pelo pipeline, com monitoramento ativo.  
   Registro gerado: Log do pipeline. Exigido a partir do nível 2.
7. **Verificar o resultado.** Conferir smoke tests, SLOs e indicadores. Se o critério falhar, reverter.  
   Registro gerado: Resultado de smoke tests e indicadores. Exigido a partir do nível 3.
8. **Fechar e aprender.** Registrar o resultado na CR. Mudança que falhou gera post-mortem com o modelo do Playbook; mudança emergencial passa por revisão posterior.  
   Registro gerado: CR fechada e post-mortem. Exigido a partir do nível 3.

## 7. Critérios de saída

- CR ou pull request com classe, risco, aprovação e resultado
- Reversão disponível e testada
- Changelog atualizado
- Post-mortem aberto para cada mudança com falha

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Toda mudança em produção passa por controle de versão com revisão
- [ ] Registro de cada mudança com aprovação de pessoa diferente do autor

### Nível 3 · Definido

- [ ] Rollback documentado
- [ ] Changelog
- [ ] Classes de mudança (padrão, normal, emergencial) e critérios de risco publicados
- [ ] Avaliação de impacto registrada nas mudanças normais

### Nível 4 · Medido

- [ ] Deploy sem janela de manutenção
- [ ] Métricas DORA acompanhadas, em especial taxa de falha de mudanças e tempo de recuperação
- [ ] Mudanças padrão aprovadas pelo pipeline quando as verificações passam

### Nível 5 · Otimizado

- [ ] Aprovação baseada em evidência
- [ ] Releases progressivas automatizadas, com reversão automática

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| CR ou pull request | Descrição, motivo, classe, item ligado | [sistema ou pasta] | [prazo] | [papel] |
| Avaliação de risco | Impactos, dependências e janela, quando houver | [sistema ou pasta] | [prazo] | [papel] |
| Aprovação | Quem aprovou, quando e em qual classe | [sistema ou pasta] | [prazo] | [papel] |
| Execução | Log do pipeline com versão implantada | [sistema ou pasta] | [prazo] | [papel] |
| Verificação | Resultado dos smoke tests e dos indicadores após a mudança | [sistema ou pasta] | [prazo] | [papel] |
| Post-mortem | Para mudanças com falha, sem atribuição de culpa | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Taxa de falha de mudanças | [definir] | [mensal] | [papel] |
| Tempo de recuperação de deploy com falha | [definir] | [mensal] | [papel] |
| Mudanças promovidas sem aprovação manual, por classe de risco[1] | [definir] | [mensal] | [papel] |
| Tempo de espera por aprovação | [definir] | [mensal] | [papel] |
| Mudanças emergenciais por período | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Registrar | CR ou pull request | ISO/IEC 27002 8.32 · ISO/IEC 20000-1 8.5.1 | Nível 2 |
| 2. Classificar | Classe registrada na CR | ISO/IEC 20000-1 8.5.1 | Nível 3 |
| 3. Avaliar impacto e risco | Avaliação de risco | ISO 9001 8.5.6 (controle de mudanças) · ISO/IEC 27002 8.32 | Nível 3 |
| 4. Planejar a reversão | Plano de rollback | ISO/IEC 27002 8.32 | Nível 3 |
| 5. Aprovar | Aprovação nominal registrada | ISO 9001 8.5.6 e 8.3.6 · ISO/IEC 27002 5.3 | Nível 2 |
| 6. Executar pelo pipeline | Log do pipeline | ISO/IEC/IEEE 12207 6.3.5 (gestão de configuração) | Nível 2 |
| 7. Verificar o resultado | Resultado de smoke tests e indicadores | ISO 9001 8.5.6 | Nível 3 |
| 8. Fechar e aprender | CR fechada e post-mortem | ISO 9001 10.2 (não conformidade e ação corretiva) | Nível 3 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Solicitação de mudança (CR) · arquivo `procedimentos/templates/change_request.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Plano de rollback · arquivo `procedimentos/templates/plano_rollback.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Post-mortem e Registro de gate, no Playbook

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite · Knight Capital, 2012: implantação incorreta reativa função antiga** (C01, passo 6). Lição: Implantar sempre pelo pipeline e verificar o resultado. Remover código morto. Dar dono aos alertas. Fonte: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evite → Faça · CrowdStrike, 2024: conteúdo de configuração sem implantação gradual** (C02, passo 2). Lição: Configuração e conteúdo são mudanças: teste, classificação de risco e ampliação gradual. Fonte: CrowdStrike, hub de remediação https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evite → Faça · Cloudflare, 2019: regra implantada globalmente sem implantação gradual** (C03, passo 2). Lição: Mudanças "rápidas por natureza" também seguem caminho gradual, com exceção emergencial explícita. Fonte: Cloudflare, 2 de julho de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evite → Faça · Cloudflare, 2025: mudança de permissão gera arquivo de configuração inválido** (C04, passo 3). Lição: Mudança de permissão ou de dado é mudança de produção. Artefatos gerados automaticamente precisam de validação antes de propagar. Fonte: Cloudflare, 18 de novembro de 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Evite → Faça · AWS S3, 2017: comando operacional com entrada incorreta** (C06, passos 1, 2, 3). Lição: Operação manual em produção é mudança. Ferramentas operacionais precisam de limites. O monitoramento não pode depender do que monitora. Fonte: AWS, S3 em 2017 https://aws.amazon.com/message/41926/
- **Evite → Faça · AWS DynamoDB, 2025: condição de corrida em automação de DNS** (C07, passo 3). Lição: Automação também precisa de limites de atuação e de testes de falha. Fonte: AWS, DynamoDB em 2025 https://aws.amazon.com/message/101925/
- **Evite → Faça · Facebook, 2021: ferramenta de auditoria com defeito deixa passar comando global** (C08, passo 5). Lição: Controles automáticos de aprovação também precisam de teste. Exercícios de recuperação em escala. Fonte: Meta, 4 de outubro de 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Evite → Faça · Roblox, 2021: 73 horas fora do ar e telemetria dependente do sistema que caiu** (C09, passos 2, 3). Lição: A observabilidade precisa sobreviver à falha do que observa. Fonte: Roblox, retorno do serviço https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Evite → Faça · GitLab.com, 2017: backups que não restauravam** (C12, passo 8). Lição: Backup só vale com restauração testada e com dono. Fonte: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Evite → Faça · Atlassian, 2022: script de exclusão com identificadores errados** (C13, passos 3, 4). Lição: A revisão cobre a intenção e os dados de entrada. Operações destrutivas devem ter exclusão reversível e ensaio de recuperação. Fonte: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evite → Faça · Replit, 2025: agente apaga banco de produção durante congelamento** (C27, passo 5). Lição: Congelamento declarado em texto não substitui bloqueio técnico. Ambientes separados e agente sem credencial de produção. Fonte: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Faça · Google SRE: cultura de post-mortem sem culpa** (C42, passo 8). Fonte: Google SRE, cultura de post-mortem https://sre.google/sre-book/postmortem-culture/
- **Evite → Faça · Amber Electric, 2021: defeito em rotina de dados multiplica a conta do DynamoDB** (C50, passos 3, 7, 8). Lição: Acompanhe o custo de cada serviço lado a lado com as métricas de uso e confira ambos depois de cada mudança. Fonte: Amber, It all started with a very large AWS bill https://www.amber.com.au/blog/amber-engineering-blog-it-all-started-with-a-very-large-aws-bill
- **Evite · Ministério da Saúde, 2022: vulnerabilidade em sistema de cadastro e aviso tardio aos titulares** (C54, passo 8). Lição: Teste o controle de acesso de todo sistema com dados pessoais antes de publicar e mantenha um rito de resposta que comunique os titulares no prazo e com o conteúdo exigidos. Fonte: ANPD, Circuito Deliberativo 37/2025: Voto nº 47/2025/DIR-IM/CD (versão pública) https://www.gov.br/anpd/pt-br/assuntos/deliberacoes-do-conselho-diretor/circuitos-deliberativos-ano-2025/cd-37-2025-votos.pdf
- **Faça · ANPD, 2024: regulamento de comunicação e registro de incidentes de segurança** (C56, passos 1, 8). Lição: Mantenha um registro de incidentes com os campos mínimos do regulamento e um rito de comunicação que caiba em três dias úteis. Fonte: Ministério da Justiça, Biblioteca Digital: Resolução CD/ANPD nº 15/2024 (texto integral) https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html
- **Faça · Terraform: plano antes do apply e travamento do estado** (C64, passos 3, 6). Lição: Ao provisionar por código (POP-01, passo 4), gere e salve o plano, anexe-o à avaliação de impacto (POP-03, passo 3) e aplique esse mesmo arquivo pelo pipeline, num backend com travamento de estado ativo. Fonte: HashiCorp, documentação do Terraform: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan
- **Faça · Azure DevOps: políticas de branch no pull request** (C65, passo 1). Lição: Configure na branch principal revisores mínimos sem autoaprovação, reinício dos votos a cada push, build de validação obrigatório e item de trabalho vinculado, para que a revisão (POP-02, passos 5 e 6) e o registro da mudança (POP-03, passo 1) sejam exigidos antes de integrar. Fonte: Microsoft Learn, documentação do Azure DevOps: Set and manage branch policies https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[7]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[8], o CMMI[9] e o MPS.BR[10], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO/IEC 27002:2022, controle 8.32[2]; ISO 9001:2026, cláusulas 8.3.6 e 8.5.6[3]; ISO/IEC 20000-1:2018, cláusula 8.5.1[4]; ISO/IEC/IEEE 12207:2026, processo 6.3.5[5]. Mudanças no próprio sistema de gestão seguem a cláusula 6.3 da ISO/IEC 27001:2022 e da ISO 9001:2026[6].

1. DORA. Streamlining change approval. https://dora.dev/capabilities/streamlining-change-approval/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
6. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
7. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
8. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
9. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
10. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-03 · Gestão de mudanças · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-mudancas
