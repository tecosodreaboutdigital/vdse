<!--
VDSE · Plano de rollback · POP-03 e POP-05
Instruções para agentes de código:
- Descreva passos executáveis, na ordem, com comandos ou links para o pipeline.
- Se a mudança altera dados ou esquema, descreva como restaurar o estado anterior.
-->

# Plano de rollback · [CR ou release]

| Campo | Valor |
|---|---|
| Versão atual | [x.y.z] |
| Versão de retorno | [x.y.z] |
| Responsável | [nome] |
| Tempo máximo para reverter | [minutos] |

## Critério objetivo para reverter
[Ex.: taxa de erro acima do SLO por 5 minutos, ou falha em smoke test]

## Mecanismo
- [ ] Desligar feature flag: [nome]
- [ ] Reimplantar versão anterior pelo pipeline
- [ ] Restaurar dados ou esquema: [procedimento]

## Passos
1. [passo]
2. [passo]
3. Verificar smoke tests e indicadores após a reversão

## Ensaio
- Data do ensaio em homologação: [AAAA-MM-DD] · Resultado: [ok / ajustes]

## Comunicação
[Quem avisar e por qual canal]

---
Modelo do VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciado sob CC BY-NC 4.0 (uso não comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br
