---
documento: VDSE-POP-02
titulo: "Codificação e revisão"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-codificacao
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-02 · Codificação e revisão
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-02 · Codificação e revisão

Procedimento Operacional Padrão do VDSE · Dimensão 08 · Integração, entrega e release

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-02 (substitua pelo código da sua organização) |
| Título | Codificação e revisão |
| Processo na escala VDSE | Dimensão 08 · Integração, entrega e release |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Garantir que todo código integrado ao tronco siga os padrões da equipe e tenha sido revisado por pessoa diferente do autor, com a revisão registrada na plataforma de desenvolvimento.

## 2. Escopo

Código de produto, infraestrutura como código, definições de pipeline e mudanças produzidas por agentes de código.

## 3. Termos e definições

- **Agente de IA.** Sistema baseado em modelo de linguagem que planeja e executa ações com ferramentas para atingir um objetivo, sob limites definidos.
- **Backlog.** Lista priorizada do trabalho a fazer. No VDSE, cada item precisa estar ligado a uma hipótese de valor.
- **CR.** Change request, ou solicitação de mudança: registro formal de uma mudança proposta, com motivo, impacto, risco, plano de reversão e aprovação.
- **Evals.** Testes para sistemas de IA: uma entrada, uma lógica de avaliação e uma medida de sucesso, executados de forma repetível.
- **Spec.** Especificação do comportamento esperado de uma funcionalidade, com critérios de aceite. No VDSE, também é contexto para agentes.
- **Teste de mutação.** Técnica que altera o código de propósito e verifica se a suíte de testes percebe. Mede a eficácia dos testes, não só a cobertura.
- **Trunk-based development.** Prática de integrar mudanças pequenas e frequentes em um único ramo principal.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Autor da mudança, pessoa ou agente sob supervisão | [nome e cargo] |
| Aprova | Revisor designado, diferente do autor; donos do código nas áreas críticas | [nome e cargo] |
| Audita | Qualidade | [nome e cargo] |

## 5. Entradas

- Guia de codificação da equipe
- Checklist de revisão
- Spec com critérios de aceite
- Regras de análise estática

## 6. Procedimento

1. **Abrir branch curto.** Criar branch de vida curta a partir do tronco, ligado a um item de backlog ou a uma CR[1].  
   Registro gerado: Branch ligado a item ou CR. Exigido a partir do nível 3.
2. **Implementar.** Seguir o guia de codificação e as regras de codificação segura. Agentes de código recebem o guia e a spec como contexto.  
   Registro gerado: Commits atribuídos ao autor. Exigido a partir do nível 2.
3. **Verificar antes do pedido.** Rodar lint, testes de unidade, análise estática e varredura de segredos.  
   Registro gerado: Relatórios de lint, testes e análise estática. Exigido a partir do nível 3.
4. **Abrir o pull request.** Usar o modelo do VDSE: objetivo, item ligado, classe da mudança, riscos, testes e evidências[2].  
   Registro gerado: Pull request preenchido pelo modelo. Exigido a partir do nível 3.
5. **Revisar.** O revisor aplica o checklist e registra comentários e aprovação na plataforma[3]. Código produzido por agente tem revisão humana obrigatória.  
   Registro gerado: Comentários e aprovação na plataforma. Exigido a partir do nível 2.
6. **Resolver e aprovar.** O autor responde aos comentários. A proteção de branch impede merge sem aprovação e sem verificações verdes.  
   Registro gerado: Configuração de proteção de branch. Exigido a partir do nível 3.
7. **Integrar.** Fazer o merge no tronco e remover o branch.  
   Registro gerado: Merge registrado no tronco. Exigido a partir do nível 2.

## 7. Critérios de saída

- Aprovação registrada por pessoa diferente do autor
- Verificações obrigatórias verdes
- Item de backlog ou CR vinculado
- Branch removido após o merge

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Controle de versão com revisão de código
- [ ] Guia de revisão escrito
- [ ] Segredos fora do código
- [ ] Aprovação de pessoa diferente do autor antes do merge *(recomendado)*

### Nível 3 · Definido

- [ ] Trunk-based development, com branches de vida curta
- [ ] Análise estática no pipeline, com regras que cobrem a CWE Top 25
- [ ] Revisão humana obrigatória para código de agentes
- [ ] Modelo de pull request padrão da organização e proteção de branch *(recomendado)*

### Nível 4 · Medido

- [ ] Medidas de qualidade de código segundo a ISO/IEC 5055
- [ ] Testes de mutação nos módulos críticos
- [ ] Tempo de revisão e tamanho de pull request acompanhados *(recomendado)*

### Nível 5 · Otimizado

- [ ] Testes e evals mantidos com apoio de agentes, sob revisão
- [ ] Regras do guia de codificação verificadas automaticamente no pipeline *(recomendado)*

Itens marcados como recomendado detalham, em nível operacional, o que a escala de maturidade do VDSE pede, mas ainda não constam dela: são recomendações, propostas para a próxima revisão da escala. Os demais itens repetem a escala e são exigidos no nível indicado.

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| Histórico de commits | Autor, data e mensagem de cada mudança | [sistema ou pasta] | [prazo] | [papel] |
| Pull request | Descrição pelo modelo, comentários, aprovação e verificações | [sistema ou pasta] | [prazo] | [papel] |
| Proteção de branch | Configuração que exige aprovação e verificações antes do merge | [sistema ou pasta] | [prazo] | [papel] |
| Relatório de análise estática | Alertas encontrados e tratamento dado | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Pull requests com aprovação de terceiro | 100% | [mensal] | [papel] |
| Tempo até a primeira revisão | [definir] | [mensal] | [papel] |
| Tamanho médio do pull request | [definir] | [mensal] | [papel] |
| Defeitos encontrados na revisão comparados aos escapados para produção | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Abrir branch curto | Branch ligado a item ou CR | ISO/IEC/IEEE 12207 6.3.5 (gestão de configuração) | Nível 3 |
| 2. Implementar | Commits atribuídos ao autor | ISO/IEC 27002 8.28 (codificação segura) e 8.4 (acesso ao código-fonte) | Nível 2 |
| 3. Verificar antes do pedido | Relatórios de lint, testes e análise estática | ISO/IEC 27002 8.28 · ISO/IEC/IEEE 12207 6.4.9 (verificação) | Nível 3 |
| 4. Abrir o pull request | Pull request preenchido pelo modelo | ISO 9001 7.5 (informação documentada) | Nível 3 |
| 5. Revisar | Comentários e aprovação na plataforma | ISO/IEC 27002 5.3 (segregação de funções) · ISO 9001 8.3.4 (controles de projeto e desenvolvimento) | Nível 2 |
| 6. Resolver e aprovar | Configuração de proteção de branch | ISO/IEC 27002 8.4 e 8.32 | Nível 3 |
| 7. Integrar | Merge registrado no tronco | ISO/IEC/IEEE 12207 6.4.7 (implementação) | Nível 2 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Modelo de pull request · arquivo `.github/pull_request_template.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Checklist de revisão de código · arquivo `procedimentos/templates/checklist_revisao.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Definition of Done por nível · arquivo `procedimentos/templates/definition_of_done_por_nivel.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Spec e ADR, no Playbook

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite · Knight Capital, 2012: implantação incorreta reativa função antiga** (C01, passo 5). Lição: Implantar sempre pelo pipeline e verificar o resultado. Remover código morto. Dar dono aos alertas. Fonte: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evite → Faça · Google Cloud, 2025: código novo sem feature flag e sem tratamento de erro** (C05, passo 5). Lição: Implantar sem expor e ativar por flag. Validar dados replicados globalmente. Fonte: Google Cloud, incidente de 12 de junho de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evite → Faça · Atlassian, 2022: script de exclusão com identificadores errados** (C13, passo 5). Lição: A revisão cobre a intenção e os dados de entrada. Operações destrutivas devem ter exclusão reversível e ensaio de recuperação. Fonte: Atlassian, PIR https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage
- **Evite → Faça · Extensão Amazon Q para VS Code, 2025: código malicioso em versão oficial** (C26, passos 5, 6). Lição: Tokens de CI com escopo mínimo. Confirmação humana para ações de risco de agentes. Fonte: AWS, boletim AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Evite · Gemini CLI, 2025: agente não confere o resultado do próprio comando** (C28, passo 3). Lição: O agente verifica cada passo (leitura depois de escrita), cria pontos de retorno e opera em área isolada. Fonte: Gemini CLI, relato do usuário https://github.com/google-gemini/gemini-cli/issues/4586
- **Evite · Lovable, 2025: RLS insuficiente em aplicações geradas (CVE-2025-48757)** (C29, passo 5). Lição: Código gerado passa pelos mesmos gates. No checklist de revisão: RLS ativa, políticas restritivas e nenhuma chave privilegiada no cliente. Fonte: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Evite · Veracode, 2025: segurança do código gerado por IA** (C31, passo 5). Lição: SAST e revisão humana obrigatórios para código gerado. Fonte: Veracode, relatório de 2025 https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Evite · Perry et al., 2023: assistentes de IA e excesso de confiança** (C32, passo 5). Lição: Sensação de segurança não serve como evidência. Fonte: Perry et al., CCS 2023 https://arxiv.org/abs/2211.03622
- **Faça · Google: revisão de código moderna** (C41, passos 1, 4, 5). Fonte: Google Research, revisão de código https://research.google/pubs/modern-code-review-a-case-study-at-google/
- **Faça · Google: verificação de proveniência na implantação (Binary Authorization for Borg)** (C43, passo 6). Fonte: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[8]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[9], o CMMI[10] e o MPS.BR[11], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO/IEC 27002:2022, controles 5.3, 8.4 e 8.28[4]; ISO 9001:2026, cláusula 8.3.4[5]; ISO/IEC/IEEE 12207:2026, processos 6.4.7 e 6.4.9[6]; CWE Top 25[7].

1. trunkbaseddevelopment.com. Trunk Based Development. https://trunkbaseddevelopment.com/
2. GitHub Docs. Creating a pull request template for your repository. https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository
3. Google. Code Review Developer Guide. https://google.github.io/eng-practices/review/
4. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
5. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
6. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
7. MITRE. CWE Top 25 Most Dangerous Software Weaknesses. https://cwe.mitre.org/top25/
8. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
9. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
10. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
11. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-02 · Codificação e revisão · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-codificacao
