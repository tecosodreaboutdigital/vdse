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
- [ ] Inventário de ambientes com responsável *(recomendado)*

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

Itens marcados como recomendado detalham, em nível operacional, o que a escala de maturidade do VDSE pede, mas ainda não constam dela: são recomendações, propostas para a próxima revisão da escala. Os demais itens repetem a escala e são exigidos no nível indicado.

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

## 13. Aviso sobre certificação

Os POPs do VDSE ajudam a produzir as evidências que auditorias e avaliações pedem. Eles não certificam a empresa, não garantem conformidade e não equivalem a nenhum nível de ISO, CMMI ou MPS.BR. A certificação em normas como a ISO 9001 e a ISO/IEC 27001 avalia o sistema de gestão da organização e é concedida por organismos de certificação independentes; a própria ISO não realiza certificação[6]. A maturidade de processos é avaliada por outros modelos, como a família ISO/IEC 33000[7], o CMMI[8] e o MPS.BR[9], cada um com regras próprias de avaliação.

## 14. Normas e referências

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

VDSE-POP-01 · Ambientes · modelo VDSE 1.4, dezembro de 2026. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios.
Licenciado sob Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br. Pode ser copiado, adaptado e compartilhado para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor.
Origem: https://vdse.aboutdigital.com.br/procedimentos.html#pop-ambientes
