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
- [ ] Pipeline definido como código e logs retidos *(recomendado)*

### Nível 4 · Medido

- [ ] SBOM por release e Scorecard nas dependências
- [ ] Feature flags e canário
- [ ] Métricas DORA acompanhadas
- [ ] Controle de testes instáveis

### Nível 5 · Otimizado

- [ ] Cadeia de suprimentos com SLSA
- [ ] Entrega contínua até produção, com aprovação baseada em evidência
- [ ] Proveniência assinada por plataforma de build hospedada, nível Build L2 ou superior da SLSA *(recomendado)*

Itens marcados como recomendado detalham, em nível operacional, o que a escala de maturidade do VDSE pede, mas ainda não constam dela: são recomendações, propostas para a próxima revisão da escala. Os demais itens repetem a escala e são exigidos no nível indicado.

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

## 13. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[9]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[10], o CMMI[11] e o MPS.BR[12], cada um com regras próprias de avaliação.

## 14. Normas e referências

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

## 15. Histórico de revisões

| Versão | Data | Descrição da mudança | Responsável |
|---|---|---|---|
| VDSE 1.4 | 2026-12-01 | Modelo publicado pelo VDSE. | Fernando “Teco” Sodré · About Digital Inovação em Negócios |
| [1.0] | [AAAA-MM-DD] | [Adaptação para a organização] | [nome] |

## 16. Aprovação

| Papel | Nome | Assinatura | Data |
|---|---|---|---|
| Elaborado por |  |  |  |
| Revisado por |  |  |  |
| Aprovado por |  |  |  |

---

VDSE-POP-04 · Pipeline de CI/CD · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-pipeline
