---
documento: VDSE-POP-05
titulo: "Release e reversão"
tipo: Procedimento Operacional Padrão (POP)
versao_do_modelo: "1.4"
data: 2026-12-01
idioma: pt-BR
origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-release
licenca: CC BY-NC 4.0
licenca_url: https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
autor: "Fernando “Teco” Sodré · About Digital Inovação em Negócios"
---

<!--
VDSE · VDSE-POP-05 · Release e reversão
Instruções para agentes de código:
- Preencha os campos entre colchetes com dados da organização; não invente nomes, prazos nem metas.
- Mantenha a matriz de rastreabilidade coerente com os passos: cada passo gera um registro.
- Não cite cláusula ou controle de norma sem conferir na fonte oficial.
- Mantenha o crédito e a licença CC BY-NC 4.0 no rodapé e indique as alterações feitas.
-->

# VDSE-POP-05 · Release e reversão

Procedimento Operacional Padrão do VDSE · Dimensão 08 · Integração, entrega e release

> Licença [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor.

## Controle do documento

| Campo | Valor |
|---|---|
| Código | VDSE-POP-05 (substitua pelo código da sua organização) |
| Título | Release e reversão |
| Processo na escala VDSE | Dimensão 08 · Integração, entrega e release |
| Versão do modelo VDSE | 1.4 |
| Versão na organização | [x.y] |
| Dono do processo | [nome e cargo] |
| Nível de maturidade declarado | [2 \| 3 \| 4 \| 5] |
| Vigência a partir de | [AAAA-MM-DD] |
| Próxima revisão | [AAAA-MM-DD] |
| Classificação | [uso interno] |

## 1. Objetivo

Liberar versões de forma controlada, comunicada e reversível, separando a implantação do código da liberação da funcionalidade ao usuário.

## 2. Escopo

Releases de produtos, APIs publicadas e mudanças de configuração com efeito para o usuário.

## 3. Termos e definições

- **API.** Application Programming Interface. Contrato pelo qual sistemas trocam dados e funções.
- **Definition of Done.** Estado em que o trabalho atende às medidas de qualidade exigidas para ser considerado concluído e submetido ao gate.

## 4. Papéis e responsabilidades

| Papel | Quem | Nome na organização |
|---|---|---|
| Executa | Responsável pelo release na equipe | [nome e cargo] |
| Aprova | Product owner e tech lead | [nome e cargo] |
| Audita | Qualidade | [nome e cargo] |

## 5. Entradas

- Versão candidata aprovada no pipeline
- Changelog
- Plano de rollback
- Critérios de liberação e de reversão

## 6. Procedimento

1. **Definir versão e conteúdo.** Atribuir a versão semântica e atualizar o changelog.  
   Registro gerado: Changelog. Exigido a partir do nível 2.
2. **Confirmar a liberação.** Conferir quality gates, Definition of Done e registro de gate.  
   Registro gerado: Registro de gate e Definition of Done. Exigido a partir do nível 3.
3. **Preparar a reversão.** Revisar o plano de rollback e o critério objetivo de reversão, por exemplo erro acima do SLO.  
   Registro gerado: Plano de rollback. Exigido a partir do nível 3.
4. **Implantar sem expor.** Implantar com feature flags desligadas[1] ou em canário para pequena parcela de usuários[2].  
   Registro gerado: Registro do canário ou das flags. Exigido a partir do nível 4.
5. **Ampliar.** Aumentar a exposição de forma gradual enquanto os indicadores permanecem dentro do esperado.  
   Registro gerado: Registro de exposição e indicadores. Exigido a partir do nível 4.
6. **Reverter se necessário.** Desligar a flag ou voltar a versão assim que o critério de reversão for atingido, e registrar o motivo.  
   Registro gerado: Registro de reversão. Exigido a partir do nível 3.
7. **Comunicar.** Publicar as notas de versão para usuários e áreas interessadas.  
   Registro gerado: Notas de versão publicadas. Exigido a partir do nível 3.
8. **Limpar.** Remover flags de release que já cumpriram sua função.  
   Registro gerado: Inventário de flags atualizado. Exigido a partir do nível 4.

## 7. Critérios de saída

- Versão e changelog publicados
- Exposição completa ou reversão registrada
- Flags de release antigas removidas

## 8. Exigências por nível de maturidade

Cumpra as exigências até o nível declarado da equipe neste processo. As dos níveis acima formam o plano de evolução. O nível 1 é a situação de partida e não tem procedimento.

### Nível 2 · Gerenciado

- [ ] Versionamento semântico
- [ ] Build automatizado
- [ ] Registro da versão implantada em cada ambiente

### Nível 3 · Definido

- [ ] Changelog
- [ ] Rollback documentado
- [ ] Rollback ensaiado em homologação

### Nível 4 · Medido

- [ ] Feature flags e canário
- [ ] Deploy sem janela de manutenção
- [ ] Critérios de reversão monitorados durante a ampliação

### Nível 5 · Otimizado

- [ ] Releases progressivas automatizadas
- [ ] Ampliação e reversão automáticas baseadas em evidência

## 9. Registros e evidências

| Registro | Conteúdo | Onde fica | Retenção | Responsável |
|---|---|---|---|---|
| Changelog e notas de versão | O que mudou em cada versão | [sistema ou pasta] | [prazo] | [papel] |
| Plano de rollback | Passos, responsável e critério de reversão | [sistema ou pasta] | [prazo] | [papel] |
| Registro de exposição | Percentual de usuários por etapa e indicadores observados | [sistema ou pasta] | [prazo] | [papel] |
| Registro de reversão | Motivo, horário e versão restaurada | [sistema ou pasta] | [prazo] | [papel] |
| Inventário de flags | Flags ativas, finalidade, responsável e data prevista de remoção | [sistema ou pasta] | [prazo] | [papel] |

## 10. Indicadores

| Indicador | Meta | Frequência | Responsável |
|---|---|---|---|
| Releases revertidas por período | [definir] | [mensal] | [papel] |
| Tempo de recuperação após reversão | [definir] | [mensal] | [papel] |
| Idade média das flags de release | [definir] | [mensal] | [papel] |
| Taxa de falha de mudanças | [definir] | [mensal] | [papel] |

## 11. Matriz de rastreabilidade

| Passo | Registro gerado | Norma e cláusula ou controle | A partir do nível |
|---|---|---|---|
| 1. Definir versão e conteúdo | Changelog | ISO/IEC/IEEE 12207 6.3.5 (gestão de configuração) | Nível 2 |
| 2. Confirmar a liberação | Registro de gate e Definition of Done | ISO 9001 8.6 (liberação de produtos e serviços) | Nível 3 |
| 3. Preparar a reversão | Plano de rollback | ISO/IEC 27002 8.32 | Nível 3 |
| 4. Implantar sem expor | Registro do canário ou das flags | ISO/IEC 20000-1 8.5.3 (gestão de release e implantação) | Nível 4 |
| 5. Ampliar | Registro de exposição e indicadores | ISO/IEC/IEEE 12207 6.4.10 (transição) | Nível 4 |
| 6. Reverter se necessário | Registro de reversão | ISO 9001 8.7 (controle de saídas não conformes) | Nível 3 |
| 7. Comunicar | Notas de versão publicadas | ISO/IEC 20000-1 8.5.3 | Nível 3 |
| 8. Limpar | Inventário de flags atualizado | ISO/IEC 27002 8.9 (gestão de configuração) | Nível 4 |

Títulos de cláusulas em tradução livre. O texto das normas é pago e deve ser consultado na edição oficial.

## 12. Modelos relacionados

- Plano de rollback · arquivo `procedimentos/templates/plano_rollback.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos
- Definition of Done por nível · arquivo `procedimentos/templates/definition_of_done_por_nivel.md`, em https://vdse.aboutdigital.com.br/procedimentos.html#modelos

## 13. Casos reais relacionados

Casos públicos com fonte conferida, da seção Faça e Evite (https://vdse.aboutdigital.com.br/procedimentos.html#faca-evite). Indicar o passo que trata de um risco não significa afirmar que o procedimento teria mudado o desfecho.

- **Evite · Knight Capital, 2012: implantação incorreta reativa função antiga** (C01, passos 4, 6). Lição: Implantar sempre pelo pipeline e verificar o resultado. Remover código morto. Dar dono aos alertas. Fonte: SEC, comunicado sobre Knight Capital https://www.sec.gov/newsroom/press-releases/2013-222
- **Evite → Faça · CrowdStrike, 2024: conteúdo de configuração sem implantação gradual** (C02, passo 5). Lição: Configuração e conteúdo são mudanças: teste, classificação de risco e ampliação gradual. Fonte: CrowdStrike, hub de remediação https://www.crowdstrike.com/falcon-content-update-remediation-and-guidance-hub/
- **Evite → Faça · Cloudflare, 2019: regra implantada globalmente sem implantação gradual** (C03, passos 5, 6). Lição: Mudanças "rápidas por natureza" também seguem caminho gradual, com exceção emergencial explícita. Fonte: Cloudflare, 2 de julho de 2019 https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019
- **Evite → Faça · Google Cloud, 2025: código novo sem feature flag e sem tratamento de erro** (C05, passo 4). Lição: Implantar sem expor e ativar por flag. Validar dados replicados globalmente. Fonte: Google Cloud, incidente de 12 de junho de 2025 https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW
- **Evite → Faça · Roblox, 2021: 73 horas fora do ar e telemetria dependente do sistema que caiu** (C09, passo 4). Lição: A observabilidade precisa sobreviver à falha do que observa. Fonte: Roblox, retorno do serviço https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021
- **Evite · TSB, 2018: migração de uma só vez** (C10, passos 2, 5). Lição: Critério de prontidão verificável, ampliação gradual e supervisão de terceiros. Fonte: TSB, publicação da revisão https://www.tsb.co.uk/news-releases/slaughter-and-may.html
- **Faça · Amazon: implantações seguras sem intervenção manual** (C39, passos 4, 5, 6). Fonte: AWS Builder Center, implantações seguras https://builder.aws.com/content/3ErTKQOTKc5NIw031UePBPxTQ6I/automating-safe-hands-off-deployments
- **Faça · Google e Netflix: análise automatizada de canário (Kayenta)** (C40, passos 5, 6). Fonte: Google Cloud, Kayenta https://cloud.google.com/blog/products/gcp/introducing-kayenta-an-open-automated-canary-analysis-tool-from-google-and-netflix
- **Evite · Rite Aid, 2021: agendamento de vacina inacessível a leitor de tela e teclado** (C57, passo 2). Lição: Coloque a verificação de acessibilidade no pipeline e bloqueie a publicação de fluxo crítico com barreira conhecida. Fonte: DOJ, acordo com a Rite Aid sob o ADA (PDF) https://archive.ada.gov/rite_aid_sa.pdf
- **Evite → Faça · Banco Central do Brasil, 2025: MED 2.0 rastreia recursos além da primeira conta** (C60, passo 5). Lição: Meça a efetividade de cada mecanismo em produção e ajuste o desenho quando os dados mostrarem onde ele deixa de alcançar o problema. Fonte: Banco Central do Brasil, Voto 105/2025-BCB (MED e chaves Pix) https://normativos.bcb.gov.br/Votos/BCB/2025105/Voto_do_BC_105_2025.pdf
- **Faça · Vercel: implantação de prévia e Instant Rollback** (C62, passos 3, 4, 6). Lição: Antes de implantar (POP-05, passo 4), confira a versão numa prévia ou numa implantação de produção ainda não promovida e deixe identificada a implantação anterior para a qual o Instant Rollback vai voltar no passo 6. Fonte: Vercel, documentação: Performing an Instant Rollback on a Deployment https://vercel.com/docs/instant-rollback
- **Faça · Netlify: Deploy Previews, reversão e deploy travado** (C63, passos 4, 6). Lição: Revise a mudança no Deploy Preview do pull request (POP-02, passo 5) e, depois de uma reversão em produção (POP-05, passo 6), trave o deploy publicado para que o próximo push com publicação automática não sobrescreva a versão restaurada. Fonte: Netlify, documentação: Deploy Previews https://docs.netlify.com/deploy/deploy-types/deploy-previews/

## 14. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[7]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[8], o CMMI[9] e o MPS.BR[10], cada um com regras próprias de avaliação.

## 15. Normas e referências

ISO 9001:2026, cláusula 8.6[3]; ISO/IEC 20000-1:2018, cláusula 8.5.3[4]; ISO/IEC 27002:2022, controle 8.32[5]; ISO/IEC/IEEE 12207:2026, processo 6.4.10[6].

1. Pete Hodgson. Feature Toggles (aka Feature Flags). https://martinfowler.com/articles/feature-toggles.html
2. Danilo Sato. Canary Release. https://martinfowler.com/bliki/CanaryRelease.html
3. ISO. ISO 9001:2026, Quality management systems, Requirements. https://www.iso.org/standard/9001
4. ISO. ISO/IEC 20000-1:2018, Service management system requirements. https://www.iso.org/standard/70636.html
5. ISO. ISO/IEC 27002:2022, Information security controls. https://www.iso.org/standard/75652.html
6. ISO. ISO/IEC/IEEE 12207:2026, Software life cycle processes. https://www.iso.org/standard/90219.html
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

VDSE-POP-05 · Release e reversão · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-release
