---
documento: VDSE-POP-01
titulo: "Ambientes"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-ambientes
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-01 · Ambientes
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-01 · Ambientes

Procedimento Operacional Padrão do VDSE · Dimensão 07 · Ambientes e hospedagem

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-01 (substitua pelo código da sua organização) |
| Título | Ambientes |
| Processo na escala VDSE | Dimensão 07 · Ambientes e hospedagem |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Manter os ambientes de desenvolvimento, homologação e produção separados, reproduzíveis e com dados adequados à finalidade de cada um, para que toda mudança seja testada sem expor clientes e dados reais.

## 2. Escopo

Todos os ambientes que executam código do produto, inclusive ambientes efêmeros e sandboxes de agentes, em infraestrutura própria ou em nuvem.

## 3. Termos e definições

- **Ambiente efêmero.** Ambiente completo criado automaticamente para cada pull request e destruído depois da revisão.
- **Auditoria interna.** Avaliação sistemática conduzida pela própria organização, ou em seu nome, para verificar se o sistema de gestão atende aos requisitos.
- **Ação corretiva.** Ação que elimina a causa de uma não conformidade para evitar que ela se repita, com responsável, prazo e verificação de eficácia.
- **Homologação (staging).** Ambiente o mais parecido possível com produção, usado para validar a versão candidata.
- **Infraestrutura como código.** Ambientes e servidores descritos em arquivos versionados e criados automaticamente, em vez de configurados à mão.
- **ISO/IEC.** Normas internacionais publicadas pela ISO e pela IEC, como as séries 27000, de segurança da informação, e 25000, de qualidade de software.
- **Não conformidade.** Não atendimento a um requisito de norma, contrato ou procedimento interno, identificado em auditoria ou na operação.
- **POP.** Procedimento Operacional Padrão. Documento que descreve objetivo, escopo, papéis, passos, registros e critérios de um processo que se repete.
- **Pull request.** Pedido de integração de uma mudança ao código principal, revisado antes do merge.
- **RPO e RTO.** RPO: quanto dado se pode perder em um desastre. RTO: em quanto tempo o serviço precisa voltar.
- **Segregação de funções.** Separação entre quem executa e quem aprova uma atividade, para reduzir erro e fraude.
- **Twelve-Factor.** Doze princípios para aplicações em nuvem, como configuração por variáveis de ambiente e paridade entre ambientes.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Engenharia de plataforma ou a própria equipe de produto | [nome e cargo] |
| Aprova | Tech lead e responsável por segurança da informação | [nome e cargo] |
| Audita | Qualidade ou auditoria interna | [nome e cargo] |

## 5. Entradas

- Inventário de ambientes
- Política de acesso por papel
- Classificação de dados da dimensão 06 da escala
- Metas de RPO e RTO, nos serviços críticos

## 6. Procedimento

1. **Inventariar.** Registrar cada ambiente com finalidade, responsável, quem acessa e que tipo de dado contém.  
   Registro gerado: Inventário de ambientes. Exigido a partir do nível 2.
2. **Separar e restringir.** Manter produção com acesso mínimo, nominal e registrado. Escrita em produção fora do pipeline exige registro de exceção.  
   Registro gerado: Revisão de acessos. Exigido a partir do nível 2.
3. **Configurar por variáveis.** Manter configuração em variáveis de ambiente e segredos em cofre, nunca no código[1].  
   Registro gerado: Definição de variáveis e cofre de segredos. Exigido a partir do nível 2.
4. **Provisionar por código.** Criar ambientes a partir de definições versionadas e revisadas em pull request, como qualquer outra mudança.  
   Registro gerado: Histórico das definições de infraestrutura. Exigido a partir do nível 3.
5. **Preparar dados de teste.** Usar dados sintéticos ou anonimizados. Dado de produção fora de produção exige aprovação registrada e mascaramento.  
   Registro gerado: Aprovação e evidência de mascaramento. Exigido a partir do nível 3.
6. **Verificar paridade.** Comparar versões de runtime, configuração e dependências entre homologação e produção antes de releases relevantes.  
   Registro gerado: Relatório de paridade. Exigido a partir do nível 4.
7. **Testar a recuperação.** Restaurar backups e medir o tempo de recuperação contra as metas de RPO e RTO.  
   Registro gerado: Relatório de teste de restauração. Exigido a partir do nível 4.
8. **Revisar e corrigir.** Conferir inventário, acessos e divergências no período definido e abrir ação corretiva para cada desvio.  
   Registro gerado: Ação corretiva registrada. Exigido a partir do nível 2.

## 7. Critérios de saída

- Inventário atualizado e com responsável por ambiente
- Revisão de acessos registrada no período
- Nenhuma divergência de paridade sem registro
- Teste de restauração dentro das metas, a partir do nível 4

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Desenvolvimento, homologação e produção separados
- [ ] Configuração por variáveis de ambiente
- [ ] Acesso a produção por papel, nominal e registrado
- [ ] Inventário de ambientes com responsável

### Nível 3 · Definido

- [ ] Infraestrutura como código, revisada em pull request
- [ ] Ambientes reproduzíveis
- [ ] Dados de homologação anonimizados
- [ ] Princípios Twelve-Factor

### Nível 4 · Medido

- [ ] Ambientes efêmeros por pull request
- [ ] Paridade entre homologação e produção verificada
- [ ] Backups testados com RPO e RTO definidos
- [ ] Plano de continuidade alinhado à ISO 22301 nos serviços críticos

### Nível 5 · Otimizado

- [ ] Plataforma interna de autoatendimento
- [ ] Redundância por zonas ou regiões conforme a criticidade
- [ ] Sandbox isolado para agentes, com permissões e registros próprios

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| Inventário de ambientes | Lista datada com finalidade, responsável, acesso e classe de dados | [sistema ou pasta] | [prazo] | [papel] |
| Definições de infraestrutura | Histórico do repositório com revisão em pull request | [sistema ou pasta] | [prazo] | [papel] |
| Revisão de acessos | Registro periódico de quem tem acesso e das remoções feitas | [sistema ou pasta] | [prazo] | [papel] |
| Uso de dados de produção | Aprovação registrada e evidência de mascaramento | [sistema ou pasta] | [prazo] | [papel] |
| Relatório de paridade | Comparação entre homologação e produção por release relevante | [sistema ou pasta] | [prazo] | [papel] |
| Teste de restauração | Data, tempo medido e comparação com RPO e RTO | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Escritas em produção fora do pipeline | zero | [mensal] | [papel] |
| Divergências de paridade por release | [definir] | [mensal] | [papel] |
| Tempo para criar um ambiente completo | [definir] | [mensal] | [papel] |
| Resultado do último teste de restauração contra RPO e RTO | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Inventariar | Inventário de ambientes | ISO/IEC 27002 8.9 (gestão de configuração) · ISO 9001 7.5 (informação documentada) | Nível 2 |
| 2. Separar e restringir | Revisão de acessos | ISO/IEC 27002 5.3 (segregação de funções) e 8.31 (separação de ambientes) | Nível 2 |
| 3. Configurar por variáveis | Definição de variáveis e cofre de segredos | ISO/IEC 27002 8.9 | Nível 2 |
| 4. Provisionar por código | Histórico das definições de infraestrutura | ISO/IEC 27002 8.9 e 8.32 (gestão de mudanças) | Nível 3 |
| 5. Preparar dados de teste | Aprovação e evidência de mascaramento | ISO/IEC 27002 8.33 (informação de teste) | Nível 3 |
| 6. Verificar paridade | Relatório de paridade | ISO/IEC 27002 8.31 | Nível 4 |
| 7. Testar a recuperação | Relatório de teste de restauração | ISO/IEC 27002 8.13 (cópias de segurança) · ISO 22301 · ISO/IEC 20000-1 8.7.2 | Nível 4 |
| 8. Revisar e corrigir | Ação corretiva registrada | ISO 9001 10.2 (não conformidade e ação corretiva) | Nível 2 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Inventário de ambientes · arquivo `procedimentos/templates/inventario_ambientes.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Modelo de POP · arquivo `procedimentos/templates/modelo_pop.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Ambientes e hospedagem, na escala

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite → Faça · AWS S3, 2017: comando operacional com entrada incorreta** (C06, passo 2). Lição: Operação manual em produção é mudança. Ferramentas operacionais precisam de limites. O monitoramento não pode depender do que monitora. Fonte: AWS, S3 em 2017 https://aws.amazon.com/message/41926/
- **Evite → Faça · Facebook, 2021: ferramenta de auditoria com defeito deixa passar comando global** (C08, passo 7). Lição: Controles automáticos de aprovação também precisam de teste. Exercícios de recuperação em escala. Fonte: Meta, 4 de outubro de 2021 https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/
- **Evite → Faça · GitLab.com, 2017: backups que não restauravam** (C12, passos 2, 7). Lição: Backup só vale com restauração testada e com dono. Fonte: GitLab, post-mortem https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/
- **Evite → Faça · Atlassian, 2022: script de exclusão com identificadores errados** (C13, passo 7). Lição: A revisão cobre a intenção e os dados de entrada. Operações destrutivas devem ter exclusão reversível e ensaio de recuperação. Fonte: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evite · Tea (aplicativo), 2025: armazenamento legado esquecido e exposto** (C14, passos 1, 8). Lição: O inventário inclui armazenamentos antigos. Dado sem finalidade deve ser eliminado, conforme a política de retenção e a LGPD. Fonte: Tea, comunicado reproduzido https://simonwillison.net/2025/Jul/26/official-statement-from-tea/
- **Evite · Uber, 2014 e 2016: chave de nuvem com privilégio total em repositório de código** (C15, passos 2, 3). Lição: Segredo fora do código, menor privilégio, MFA e varredura de segredos no pipeline. Fonte: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Evite · Toyota T-Connect, 2022: chave de acesso em repositório público por quase cinco anos** (C16, passo 3). Lição: As regras de segredos valem para terceiros. Varredura contínua e rotação de chaves. Fonte: Toyota, comunicado oficial https://global.toyota/jp/newsroom/corporate/38095972.html
- **Evite · Equifax, 2017: correção crítica não aplicada** (C17, passo 1). Lição: Inventário de dependências, prazo de correção e inventário de certificados. Fonte: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Evite → Faça · CircleCI, 2023: sessão roubada de engenheiro dá acesso a produção** (C18, passo 2). Lição: Acesso a produção mínimo e auditado. Segredos em CI concentram risco e exigem rotação. Fonte: CircleCI, relatório de incidente https://circleci.com/blog/jan-4-2023-incident-report/
- **Evite → Faça · Replit, 2025: agente apaga banco de produção durante congelamento** (C27, passo 2). Lição: Congelamento declarado em texto não substitui bloqueio técnico. Ambientes separados e agente sem credencial de produção. Fonte: heise, Replit https://www.heise.de/en/news/Artificial-intelligence-Vibe-coding-service-Replit-deletes-production-database-10499597.html
- **Evite → Faça · Supabase MCP, 2025: agente com chave privilegiada lê dado não confiável** (C30, passo 2). Lição: Agente nunca recebe credencial privilegiada de produção. Fonte: General Analysis, Supabase MCP https://generalanalysis.com/blog/supabase-mcp-blog
- **Evite · Iamspe, 2022: sistema acessível sem credenciais e sem registros de acesso** (C55, passo 2). Lição: Exija autenticação em toda rota que expõe dados pessoais e guarde registros de acesso desde a primeira versão, para conseguir medir o alcance de um incidente. Fonte: ANPD, autos públicos do processo sancionador nº 00261.001969/2022-41 (Iamspe) https://www.gov.br/anpd/pt-br/assuntos/fiscalizacao/saiba-como_fiscalizamos/arquivos/iamspe-00261-0019692022-41.pdf
- **Faça · Terraform: plano antes do apply e travamento do estado** (C64, passo 4). Lição: Ao provisionar por código (POP-01, passo 4), gere e salve o plano, anexe-o à avaliação de impacto (POP-03, passo 3) e aplique esse mesmo arquivo pelo pipeline, num backend com travamento de estado ativo. Fonte: HashiCorp, documentação do Terraform: Command: plan https://developer.hashicorp.com/terraform/cli/commands/plan

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[6]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[7], o CMMI[8] e o MPS.BR[9], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO/IEC 27002:2022, controles 5.3, 8.9, 8.13, 8.31 e 8.33[2]; ISO/IEC 27001:2022, anexo A[3]; ISO 22301:2019, nos serviços críticos[4]; ISO/IEC 20000-1:2018, cláusula 8.7.2[5].

1. 12factor.net. The Twelve-Factor App. https://12factor.net/
2. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
3. ISO. ISO/IEC 27001:2022, Information security management systems. https://www.iso.org/isoiec-27001-information-security.html
4. ISO. ISO 22301:2019, Business continuity management systems. https://www.iso.org/standard/75106.html
5. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
6. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
7. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
8. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
9. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-01 · Ambientes · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-ambientes
