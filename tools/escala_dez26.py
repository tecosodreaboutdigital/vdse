"""Revisão da escala de maturidade de dezembro de 2026: os 18 detalhamentos dos POPs entram na escala.

Até aqui, os POPs marcavam com "◇ recomendado" 18 itens que a escala ainda não tinha. Esta revisão
acrescenta esses itens às dimensões 07 (Ambientes) e 08 (Integração, entrega e release), nos três
idiomas, e tira a marcação dos Procedimentos: todos os itens dos POPs passam a ser exigidos.
Idempotente. Uso: python tools/escala_dez26.py
"""
import os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ESCALA = {
    'pt': [
        ('"Desenvolvimento, homologação e produção separados. Configuração por variáveis de ambiente."',
         '"Desenvolvimento, homologação e produção separados. Configuração por variáveis de ambiente. Inventário de ambientes com responsável."'),
        ('"Controle de versão com revisão de código. Build automatizado. Versionamento semântico."',
         '"Controle de versão com revisão de código. Build automatizado. Versionamento semântico. Aprovação de pessoa diferente do autor antes do merge. Registro de cada mudança em produção e da versão implantada em cada ambiente. Datas de início e fim registradas por item."'),
        ('"CI/CD com quality gates. Trunk-based development. Rollback documentado. Changelog."',
         '"CI/CD com quality gates. Trunk-based development. Rollback documentado e ensaiado em homologação. Changelog. Modelo de pull request padrão e proteção de branch. Classes de mudança e critérios de risco publicados, com avaliação de impacto nas mudanças normais. Pipeline definido como código, com logs retidos. Fluxo visível do pedido à produção, com limites de WIP por etapa."'),
        ('"Deploys frequentes com feature flags e canário. Métricas DORA acompanhadas. Deploy sem janela de manutenção."',
         '"Deploys frequentes com feature flags e canário. Métricas DORA acompanhadas. Deploy sem janela de manutenção. Tempo de revisão e tamanho de pull request acompanhados. Mudanças padrão aprovadas pelo pipeline quando as verificações passam. Critérios de reversão monitorados durante a ampliação. Lead time e variabilidade medidos de ponta a ponta."'),
        ('"Entrega contínua até produção, com aprovação baseada em evidência. Releases progressivas automatizadas."',
         '"Entrega contínua até produção, com aprovação baseada em evidência. Releases progressivas automatizadas. Regras do guia de codificação verificadas automaticamente no pipeline. Proveniência assinada por plataforma de build hospedada, nível Build L2 ou superior da SLSA. Experimentos de melhoria do fluxo com resultado registrado."'),
    ],
    'en': [
        ('"Separate development, staging and production. Configuration through environment variables."',
         '"Separate development, staging and production. Configuration through environment variables. Environment inventory with an owner for each environment."'),
        ('"Version control with code review. Automated build. Semantic versioning."',
         '"Version control with code review. Automated build. Semantic versioning. Approval by someone other than the author before merge. Every production change recorded, along with the version deployed to each environment. Start and end dates recorded per item."'),
        ('"CI/CD with quality gates. Trunk-based development. Documented rollback. Changelog."',
         '"CI/CD with quality gates. Trunk-based development. Rollback documented and rehearsed in staging. Changelog. Standard pull request template and branch protection. Change classes and risk criteria published, with impact assessment for normal changes. Pipeline defined as code, with retained logs. Flow visible from request to production, with WIP limits per stage."'),
        ('"Frequent deployments with feature flags and canary releases. DORA metrics tracked. Deployment without maintenance windows."',
         '"Frequent deployments with feature flags and canary releases. DORA metrics tracked. Deployment without maintenance windows. Review time and pull request size tracked. Standard changes approved by the pipeline when checks pass. Rollback criteria monitored during rollout. End-to-end lead time and variability measured."'),
        ('"Continuous delivery all the way to production, with evidence-based approval. Automated progressive releases."',
         '"Continuous delivery all the way to production, with evidence-based approval. Automated progressive releases. Coding guide rules checked automatically in the pipeline. Signed provenance from a hosted build platform, SLSA Build L2 or higher. Flow improvement experiments with recorded results."'),
    ],
    'es': [
        ('"Desarrollo, staging y producción separados. Configuración por variables de entorno."',
         '"Desarrollo, staging y producción separados. Configuración por variables de entorno. Inventario de ambientes con responsable."'),
        ('"Control de versiones con revisión de código. Build automatizado. Versionado semántico."',
         '"Control de versiones con revisión de código. Build automatizado. Versionado semántico. Aprobación de una persona distinta del autor antes del merge. Registro de cada cambio en producción y de la versión desplegada en cada ambiente. Fechas de inicio y fin registradas por ítem."'),
        ('"CI/CD con quality gates. Trunk-based development. Rollback documentado. Changelog."',
         '"CI/CD con quality gates. Trunk-based development. Rollback documentado y ensayado en staging. Changelog. Plantilla estándar de pull request y protección de rama. Clases de cambio y criterios de riesgo publicados, con evaluación de impacto en los cambios normales. Pipeline definido como código, con registros conservados. Flujo visible del pedido a producción, con límites de WIP por etapa."'),
        ('"Despliegues frecuentes con feature flags y canary. Métricas DORA monitoreadas. Despliegue sin ventana de mantenimiento."',
         '"Despliegues frecuentes con feature flags y canary. Métricas DORA monitoreadas. Despliegue sin ventana de mantenimiento. Tiempo de revisión y tamaño de pull request monitoreados. Cambios estándar aprobados por el pipeline cuando las verificaciones pasan. Criterios de reversión monitoreados durante la ampliación. Lead time y variabilidad medidos de punta a punta."'),
        ('"Entrega continua hasta producción, con aprobación basada en evidencia. Releases progresivos automatizados."',
         '"Entrega continua hasta producción, con aprobación basada en evidencia. Releases progresivos automatizados. Reglas de la guía de codificación verificadas automáticamente en el pipeline. Procedencia firmada por una plataforma de build alojada, nivel Build L2 o superior de SLSA. Experimentos de mejora del flujo con resultado registrado."'),
    ],
}
ARQ = {'pt': ['site/maturidade.html', 'fonte-claude-design/Maturidade.dc.html', 'site/index.html', 'site/playbook.html', 'site/procedimentos.html',
              'fonte-claude-design/Main.dc.html', 'fonte-claude-design/Playbook.dc.html', 'fonte-claude-design/Procedimentos.dc.html'],
       'en': ['site/en/maturidade.html', 'site/en/index.html', 'site/en/playbook.html'],
       'es': ['site/es/maturidade.html', 'site/es/index.html', 'site/es/playbook.html']}

PROC = [
    (r'<span title="Recomendado: ainda não consta da escala de maturidade e será proposto na próxima revisão" style="[^"]*">◇ recomendado</span>', ''),
    (r'Os itens marcados com “◇ recomendado” detalham, em nível operacional, o que a escala de maturidade pede, mas ainda não constam dela: '
     r'são recomendações, que serão propostas na próxima revisão da escala\. Os demais itens repetem a escala e são exigidos no nível indicado\. '
     r'Na matriz de cada POP, o nível dos passos ligados a esses itens também é recomendado\.',
     'Desde a revisão de dezembro de 2026, a escala de maturidade incorpora os detalhamentos operacionais dos POPs. '
     'Todos os itens dos POPs repetem a escala e são exigidos no nível indicado, inclusive na matriz de cada POP.'),
    (r'<th style="padding: 12px 16px">A PARTIR DO NÍVEL</th>', '<th style="padding: 12px 16px">EXIGIDO A PARTIR DO</th>'),
]

def trocar(rel, pares, regex=False):
    p = os.path.join(RAIZ, rel)
    s0 = s = open(p, encoding='utf-8', newline='').read()
    n = 0
    for a, b in pares:
        if regex:
            s, k = re.subn(a, b, s)
        else:
            k = s.count(a); s = s.replace(a, b)
        n += k
    if s != s0:
        open(p, 'w', encoding='utf-8', newline='').write(s)
    return n

for lg, arqs in ARQ.items():
    for rel in arqs:
        # a busca (VDSE_IDX) repete o texto do nível 3 sem aspas: troca também essa forma
        pares = ESCALA[lg] + [(a.strip('"'), b.strip('"')) for a, b in ESCALA[lg] if 'Changelog.' in a]
        print(rel, 'trocas na escala:', trocar(rel, pares))
for rel in ['site/procedimentos.html', 'fonte-claude-design/Procedimentos.dc.html']:
    print(rel, 'marcações retiradas:', trocar(rel, PROC, regex=True))
