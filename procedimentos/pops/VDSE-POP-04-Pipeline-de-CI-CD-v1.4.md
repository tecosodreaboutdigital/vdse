---
documento: VDSE-POP-04
titulo: "Pipeline de CI/CD"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-pipeline
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-04 · Pipeline de CI/CD
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-04 · Pipeline de CI/CD

Procedimento Operacional Padrão do VDSE · Dimensão 08 · Integração, entrega e release

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-04 (substitua pelo código da sua organização) |
| Título | Pipeline de CI/CD |
| Processo na escala VDSE | Dimensão 08 · Integração, entrega e release |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Garantir que todo artefato que chega a produção seja construído, verificado e rastreado por um pipeline automatizado, com quality gates proporcionais ao nível de maturidade.

## 2. Escopo

Pipelines de integração e entrega de todos os produtos, incluindo infraestrutura como código e componentes de IA.

## 3. Termos e definições

- **CI/CD.** Integração e entrega contínuas: cada mudança é integrada, testada e preparada para produção de forma automatizada.
- **Gate.** Ponto de decisão ao fim de cada etapa: seguir, pivotar ou encerrar, com base na evidência produzida.
- **Lead time.** Tempo entre o início de um item e sua entrega. No VDSE, mede-se do pedido à produção; nas métricas DORA, do commit à produção.
- **Proveniência.** Registro verificável de como, onde e a partir de quais fontes um artefato foi construído.
- **Quality gate.** Verificação automática no pipeline que impede uma mudança de avançar se um critério de qualidade não for atendido.
- **SAST e DAST.** SAST analisa o código-fonte sem executá-lo; DAST testa a aplicação em execução, de fora para dentro.
- **SBOM.** Software Bill of Materials. Inventário dos componentes e dependências de um software.
- **SemVer.** Versionamento semântico no formato maior.menor.correção, que sinaliza a compatibilidade de cada versão.
- **SLSA.** Supply-chain Levels for Software Artifacts. Framework de níveis para proteger a cadeia de produção de software.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Engenharia ou plataforma, que mantém o pipeline | [nome e cargo] |
| Aprova | Tech lead nas mudanças do pipeline; segurança nas regras de segurança | [nome e cargo] |
| Audita | Qualidade | [nome e cargo] |

## 5. Entradas

- Matriz de quality gates por nível
- Estratégia de testes do Playbook
- Regras de segurança e de dependências
- Política de retenção de registros

## 6. Procedimento

1. **Definir o pipeline como código.** Versionar e revisar a definição do pipeline como qualquer outra mudança.  
   Registro gerado: Definição versionada. Exigido a partir do nível 3.
2. **Commit.** Executar lint, testes de unidade, SAST e varredura de segredos.  
   Registro gerado: Relatórios de lint, testes e SAST. Exigido a partir do nível 2.
3. **Build.** Gerar artefato imutável, com versão semântica[1], varredura de dependências e SBOM[2].  
   Registro gerado: Artefato versionado, SBOM e varredura de dependências. Exigido a partir do nível 2.
4. **Integração.** Executar testes de integração, contrato e aceite e, quando houver IA, os evals.  
   Registro gerado: Relatórios de testes e evals. Exigido a partir do nível 3.
5. **Homologação.** Implantar o mesmo artefato e executar end-to-end, acessibilidade, DAST e performance.  
   Registro gerado: Relatórios de end-to-end, DAST e performance. Exigido a partir do nível 3.
6. **Aprovação.** Registrar o gate humano ou a aprovação automática por evidência, conforme a classe da mudança no POP-03.  
   Registro gerado: Registro do gate ou da aprovação automática. Exigido a partir do nível 3.
7. **Produção.** Implantar com canário, smoke tests e monitoramento de SLO[3].  
   Registro gerado: Registro do canário e dos smoke tests. Exigido a partir do nível 4.
8. **Guardar as evidências.** Reter logs, relatórios e proveniência do artefato pelo prazo definido na política.  
   Registro gerado: Logs e proveniência retidos. Exigido a partir do nível 3.

## 7. Critérios de saída

- Todos os quality gates verdes, ou exceção aprovada e registrada
- Artefato rastreável ao commit e à CR
- Evidências retidas conforme a política

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Build automatizado
- [ ] Versionamento semântico
- [ ] Varredura de dependências
- [ ] Testes de unidade nos módulos críticos

### Nível 3 · Definido

- [ ] CI/CD com quality gates
- [ ] Análise estática de código no pipeline
- [ ] Testes de aceite, integração e contrato automatizados
- [ ] DAST automatizado em homologação
- [ ] Pipeline definido como código e logs retidos

### Nível 4 · Medido

- [ ] SBOM por release e Scorecard nas dependências
- [ ] Feature flags e canário
- [ ] Métricas DORA acompanhadas
- [ ] Controle de testes instáveis

### Nível 5 · Otimizado

- [ ] Cadeia de suprimentos com SLSA
- [ ] Entrega contínua até produção, com aprovação baseada em evidência
- [ ] Proveniência assinada por plataforma de build hospedada, nível Build L2 ou superior da SLSA

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| Definição do pipeline | Arquivo versionado com histórico de revisão | [sistema ou pasta] | [prazo] | [papel] |
| Execuções | Log de cada execução com commit, versão e resultado de cada gate | [sistema ou pasta] | [prazo] | [papel] |
| Relatórios de teste e de segurança | Resultados de testes, SAST, DAST e dependências | [sistema ou pasta] | [prazo] | [papel] |
| SBOM e proveniência | Inventário de componentes e registro de como o artefato foi construído[4] | [sistema ou pasta] | [prazo] | [papel] |
| Exceções | Quality gate ignorado com aprovação, motivo e prazo | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Lead time de mudanças | [definir] | [mensal] | [papel] |
| Frequência de deploy[5] | [definir] | [mensal] | [papel] |
| Execuções verdes na primeira tentativa | [definir] | [mensal] | [papel] |
| Duração do pipeline | [definir] | [mensal] | [papel] |
| Testes instáveis | [definir] | [mensal] | [papel] |
| Vulnerabilidades críticas abertas | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Definir o pipeline como código | Definição versionada | ISO/IEC 27002 8.32 · ISO/IEC/IEEE 12207 6.3.5 | Nível 3 |
| 2. Commit | Relatórios de lint, testes e SAST | ISO/IEC 27002 8.28 e 8.25 (ciclo de vida seguro) | Nível 2 |
| 3. Build | Artefato versionado, SBOM e varredura de dependências | ISO/IEC 27002 8.8 (vulnerabilidades técnicas) · SLSA | Nível 2 |
| 4. Integração | Relatórios de testes e evals | ISO/IEC/IEEE 12207 6.4.8 (integração) e 6.4.9 (verificação) | Nível 3 |
| 5. Homologação | Relatórios de end-to-end, DAST e performance | ISO/IEC 27002 8.29 (testes de segurança) | Nível 3 |
| 6. Aprovação | Registro do gate ou da aprovação automática | ISO 9001 8.6 (liberação de produtos e serviços) | Nível 3 |
| 7. Produção | Registro do canário e dos smoke tests | ISO 9001 8.6 · ISO/IEC/IEEE 12207 6.4.10 (transição) | Nível 4 |
| 8. Guardar as evidências | Logs e proveniência retidos | ISO 9001 7.5 · SLSA | Nível 3 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Matriz de quality gates · arquivo `procedimentos/templates/matriz_quality_gates.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Definition of Done por nível · arquivo `procedimentos/templates/definition_of_done_por_nivel.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Estratégia de testes, no Playbook

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite · Knight Capital, 2012: implantação incorreta reativa função antiga** (C01, passo 7). Lição: Implantar sempre pelo pipeline e verificar o resultado. Remover código morto. Dar dono aos alertas. Fonte: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evite → Faça · CrowdStrike, 2024: conteúdo de configuração sem implantação gradual** (C02, passo 5). Lição: Configuração e conteúdo são mudanças: teste, classificação de risco e ampliação gradual. Fonte: CrowdStrike, hub de remediação https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evite → Faça · Cloudflare, 2019: regra implantada globalmente sem implantação gradual** (C03, passo 4). Lição: Mudanças "rápidas por natureza" também seguem caminho gradual, com exceção emergencial explícita. Fonte: Cloudflare, 2 de julho de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evite → Faça · Cloudflare, 2025: mudança de permissão gera arquivo de configuração inválido** (C04, passos 4, 5). Lição: Mudança de permissão ou de dado é mudança de produção. Artefatos gerados automaticamente precisam de validação antes de propagar. Fonte: Cloudflare, 18 de novembro de 2025 https://blog.cloudflare.com/18-november-2025-outage/
- **Evite → Faça · Google Cloud, 2025: código novo sem feature flag e sem tratamento de erro** (C05, passo 5). Lição: Implantar sem expor e ativar por flag. Validar dados replicados globalmente. Fonte: Google Cloud, incidente de 12 de junho de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evite · Healthcare.gov, 2013: lançamento sem verificar requisitos de desempenho** (C11, passo 6). Lição: Gates com critério objetivo e testes de carga como evidência antes do lançamento. Fonte: GAO-14-694, Healthcare.gov https://www.gao.gov/products/gao-14-694
- **Evite · Uber, 2014 e 2016: chave de nuvem com privilégio total em repositório de código** (C15, passo 2). Lição: Segredo fora do código, menor privilégio, MFA e varredura de segredos no pipeline. Fonte: FTC, Uber (PDF) https://www.ftc.gov/system/files/documents/cases/1523054_uber_technologies_revised_analysis.pdf
- **Evite · Equifax, 2017: correção crítica não aplicada** (C17, passos 3, 4). Lição: Inventário de dependências, prazo de correção e inventário de certificados. Fonte: GAO-18-559, Equifax https://www.gao.gov/products/gao-18-559
- **Evite → Faça · CircleCI, 2023: sessão roubada de engenheiro dá acesso a produção** (C18, passo 8). Lição: Acesso a produção mínimo e auditado. Segredos em CI concentram risco e exigem rotação. Fonte: CircleCI, relatório de incidente https://circleci.com/blog/jan-4-2023-incident-report/
- **Evite · SolarWinds, 2020: implante no servidor de build** (C20, passos 3, 8). Lição: Build isolado, reprodutível e com proveniência verificável. Fonte: CrowdStrike, SUNSPOT https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/
- **Evite → Faça · Codecov, 2021: script de upload adulterado** (C21, passos 3, 4). Lição: Conferir integridade de tudo que o pipeline baixa e executa. Fonte: Codecov, atualização de segurança https://about.codecov.io/security-update/
- **Evite · xz utils, 2024: backdoor em versões publicadas** (C22, passos 3, 4). Lição: Inventário de dependências (SBOM), versões fixadas e acompanhamento de alertas. Fonte: CISA, xz utils https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094
- **Evite · tj-actions/changed-files, 2025: GitHub Action de terceiro comprometida** (C23, passos 1, 3). Lição: Revisar permissões de workflows e tratar logs como dado sensível. Fixar actions de terceiros por hash de commit é a prática do guia de hardening do GitHub citado pela CISA. Fonte: CISA, tj-actions e reviewdog https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction
- **Evite · Shai-Hulud, 2025: worm no ecossistema npm** (C24, passos 3, 4). Lição: Revisão de dependências, versões fixadas e MFA forte nas contas de publicação. Fonte: CISA, npm e Shai-Hulud https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem
- **Evite · Nx "s1ngularity", 2025: workflow vulnerável e CLIs de IA usadas contra o desenvolvedor** (C25, passo 1). Lição: Workflow de CI é código de produção. Agentes de IA não rodam com permissões amplas em máquinas que guardam segredos. Fonte: Nx, aviso de segurança oficial https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c
- **Evite → Faça · Extensão Amazon Q para VS Code, 2025: código malicioso em versão oficial** (C26, passo 1). Lição: Tokens de CI com escopo mínimo. Confirmação humana para ações de risco de agentes. Fonte: AWS, boletim AWS-2025-015 https://aws.amazon.com/security/security-bulletins/AWS-2025-015/
- **Evite · Lovable, 2025: RLS insuficiente em aplicações geradas (CVE-2025-48757)** (C29, passo 4). Lição: Código gerado passa pelos mesmos gates. No checklist de revisão: RLS ativa, políticas restritivas e nenhuma chave privilegiada no cliente. Fonte: NVD, CVE-2025-48757 https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- **Evite · Veracode, 2025: segurança do código gerado por IA** (C31, passo 4). Lição: SAST e revisão humana obrigatórios para código gerado. Fonte: Veracode, relatório de 2025 https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/
- **Faça · Amazon: implantações seguras sem intervenção manual** (C39, passos 1, 2, 3, 4, 5, 6, 7). Fonte: AWS Builder Center, implantações seguras https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Faça · Google: verificação de proveniência na implantação (Binary Authorization for Borg)** (C43, passos 7, 8). Fonte: Google Cloud, Binary Authorization for Borg https://docs.cloud.google.com/docs/security/binary-authorization-for-borg
- **Faça · npm e GitHub, 2023: proveniência assinada de pacotes** (C44, passo 8). Fonte: GitHub, proveniência de pacotes npm https://github.blog/security/supply-chain-security/introducing-npm-package-provenance/
- **Faça · DORA, 2016 e 2017: desenvolvimento baseado em trunk e branches de vida curta** (C52, passos 2, 4). Lição: Mantenha poucos branches ativos e integre ao trunk pelo menos uma vez por dia. Fonte: DORA, Capabilities: Trunk-based development https://dora.dev/capabilities/trunk-based-development/
- **Evite · Rite Aid, 2021: agendamento de vacina inacessível a leitor de tela e teclado** (C57, passos 4, 5). Lição: Coloque a verificação de acessibilidade no pipeline e bloqueie a publicação de fluxo crítico com barreira conhecida. Fonte: DOJ, acordo com a Rite Aid sob o ADA (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Faça · Governo Digital, 2016: acessibilidade exigida e verificada na contratação de desenvolvimento web** (C61, passos 4, 5, 8). Lição: Torne a acessibilidade critério de aceite, com verificação automática no recebimento e amostra humana para o que a ferramenta não alcança. Fonte: Governo Digital, Boas Práticas para Acessibilidade Digital na Contratação de Desenvolvimento WEB (v1.0, 2016) https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/acessibilidade-digital/Cartilhaversao1.0.pdf
- **Faça · Vercel: implantação de prévia e Instant Rollback** (C62, passo 5). Lição: Antes de implantar (POP-05, passo 4), confira a versão numa prévia ou numa implantação de produção ainda não promovida e deixe identificada a implantação anterior para a qual o Instant Rollback vai voltar no passo 6. Fonte: Vercel, documentação: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[9]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[10], o CMMI[11] e o MPS.BR[12], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO/IEC 27002:2022, controles 8.8, 8.25, 8.28 e 8.29[6]; ISO 9001:2026, cláusula 8.6[7]; ISO/IEC/IEEE 12207:2026, processos 6.4.8 e 6.4.9[8]; SLSA v1.2[4].

1. semver.org. Semantic Versioning 2.0.0. https://semver.org/
2. CISA. Software Bill of Materials (SBOM). https://www.cisa.gov/sbom
3. Jez Humble. What is Continuous Delivery?. https://continuousdelivery.com/
4. OpenSSF. SLSA v1.2, Build Track basics. https://slsa.dev/spec/v1.2/build-track-basics
5. DORA. DORA’s software delivery performance metrics. https://dora.dev/guides/dora-metrics/
6. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
7. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
8. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
9. ISO. Does ISO carry out certification?. https://help.iso.org/en/articles/375995-does-iso-carry-out-certification
10. ISO. ISO/IEC 33001:2015, Process assessment, Concepts and terminology. https://www.iso.org/standard/54175.html
11. CMMI Institute (ISACA). CMMI. https://cmmiinstitute.com/cmmi
12. Softex. MPS.BR, Melhoria do Processo de Software Brasileiro. https://mpsbr.softex.br/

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

VDSE-POP-04 · Pipeline de CI/CD · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-pipeline
