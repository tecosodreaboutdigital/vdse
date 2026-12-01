<!--
VDSE · Checklist de revisão de código · POP-02 Codificação e revisão
Instruções para agentes de código:
- Use este checklist para uma primeira leitura e registre cada item com ok, ajuste ou não se aplica.
- Sua revisão não substitui a aprovação humana.
-->

# Checklist de revisão · PR [número]

## Propósito
- [ ] O pull request resolve o item ligado e nada além dele
- [ ] Os critérios de aceite da spec estão atendidos

## Código
- [ ] Segue o guia de codificação da equipe
- [ ] Nomes, funções e módulos legíveis
- [ ] Sem código morto ou duplicado sem motivo

## Testes
- [ ] Testes novos ou alterados cobrem o comportamento mudado
- [ ] Casos de erro e de borda testados

## Segurança e privacidade
- [ ] Entradas validadas e saídas tratadas
- [ ] Sem segredos, chaves ou dados pessoais no código
- [ ] Dependências novas justificadas e sem vulnerabilidades críticas

## Operação
- [ ] Logs e métricas adequados à mudança
- [ ] Reversão possível e descrita no pull request

## Decisão do revisor
[aprovar / pedir ajustes] · Comentários: [texto]

---
Modelo do VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciado sob CC BY-NC 4.0 (uso não comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
