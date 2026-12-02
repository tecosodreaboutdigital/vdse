# VDSE · Value-Driven Software Engineering

Engenharia de produtos e serviços digitais orientada a valor: um método para conceber, desenvolver e comprovar o valor de produtos e serviços digitais baseados em software.

**No ar:** [vdse.aboutdigital.com.br](https://vdse.aboutdigital.com.br) · em português, [English](https://vdse.aboutdigital.com.br/en/) e [español](https://vdse.aboutdigital.com.br/es/).

© 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios · Versão 1.4, dezembro de 2026, nos três idiomas. Mais textos do autor no [Substack](https://tecofernandosodre.substack.com).

> **EN.** VDSE is a method to conceive, develop and prove the value of software-based digital products and services. This repository holds the published site in Portuguese, English and Spanish. Read it at [vdse.aboutdigital.com.br/en/](https://vdse.aboutdigital.com.br/en/).
>
> **ES.** VDSE es un método para concebir, desarrollar y comprobar el valor de productos y servicios digitales basados en software. Este repositorio contiene el sitio publicado en portugués, inglés y español. Léalo en [vdse.aboutdigital.com.br/es/](https://vdse.aboutdigital.com.br/es/).

## As quatro partes

| Página | Português | English | Español |
|---|---|---|---|
| Framework (página principal) | [/](https://vdse.aboutdigital.com.br/) | [/en/](https://vdse.aboutdigital.com.br/en/) | [/es/](https://vdse.aboutdigital.com.br/es/) |
| Playbook para equipes de desenvolvimento e qualidade | [playbook](https://vdse.aboutdigital.com.br/playbook.html) | [playbook](https://vdse.aboutdigital.com.br/en/playbook.html) | [playbook](https://vdse.aboutdigital.com.br/es/playbook.html) |
| Escala de maturidade em engenharia de software | [maturidade](https://vdse.aboutdigital.com.br/maturidade.html) | [maturity](https://vdse.aboutdigital.com.br/en/maturidade.html) | [madurez](https://vdse.aboutdigital.com.br/es/maturidade.html) |
| Procedimentos (POPs) e modelos para auditoria, desde a versão 1.4 (CC BY-NC 4.0) | [procedimentos](https://vdse.aboutdigital.com.br/procedimentos.html) | [procedures](https://vdse.aboutdigital.com.br/en/procedimentos.html) | [procedimientos](https://vdse.aboutdigital.com.br/es/procedimentos.html) |

## Estrutura do repositório

```
├── site/                      o que vai para o ar (publicado pelo Netlify)
│   ├── index.html             Framework, em português
│   ├── playbook.html          Playbook para equipes
│   ├── maturidade.html        Escala de maturidade
│   ├── procedimentos.html     Procedimentos (POPs), com a seção Faça e Evite (CC BY-NC 4.0)
│   ├── procedimentos/downloads/  os seis POPs em Markdown e PDF e o pacote .zip, em português e em en/ e es/ (CC BY-NC 4.0)
│   ├── procedimentos/casos.json  os casos reais da seção Faça e Evite, em dados estruturados (CC BY-NC 4.0)
│   ├── en/                    as mesmas três páginas em inglês (EUA)
│   ├── es/                    as mesmas três páginas em espanhol neutro da América Latina
│   ├── 404.html               página de erro nos três idiomas
│   ├── og-vdse.jpg            imagem de compartilhamento, a mesma para todas as páginas
│   ├── robots.txt             libera buscadores e robôs de IA e aponta o sitemap
│   ├── sitemap.xml            as dez páginas, com as alternativas de idioma
│   ├── llms.txt               resumo e índice para modelos de linguagem (llmstxt.org)
│   └── llms-full.txt          texto integral renderizado (também em en/ e es/)
├── fonte-claude-design/       fontes editáveis no Claude Design, em português (não publicadas)
├── procedimentos/templates/   modelos dos Procedimentos em Markdown (CC BY-NC 4.0)
├── procedimentos/pops/        os seis POPs em Markdown, cópia para leitura no GitHub (CC BY-NC 4.0)
├── .github/                   modelo de pull request dos Procedimentos (CC BY-NC 4.0)
├── tools/                     scripts que geram os metadados e os arquivos de descoberta
│   └── og/                    fonte da imagem de compartilhamento
├── netlify.toml               configuração do Netlify (publica a pasta site/, sem build)
└── README.md
```

## Como as páginas são feitas

- Cada página HTML é autocontida: estilos, scripts, logotipos e o índice de busca estão embutidos no próprio arquivo. O JavaScript monta parte do conteúdo no navegador.
- A única dependência externa é o Google Fonts (Inter e Source Serif 4). Sem conexão, o navegador usa Arial e Georgia.
- Não há etapa de build, framework, banco de dados nem coleta de dados. A autoavaliação da maturidade roda apenas no navegador e nada é enviado.
- Os links entre as partes são relativos (`index.html`, `playbook.html`, `maturidade.html`, `procedimentos.html`). Os links de idioma (o seletor PT · EN · ES e as tags `hreflang`) usam endereço completo, como pedem os buscadores, e preservam a seção aberta.
- Cada página declara `lang` e `hreflang` próprios, e o glossário, as dicas de leitura e a busca são próprios de cada idioma.
- Menu superior: Glossário e Fontes ficam num submenu, no botão com ícone de livro ao lado do seletor de idioma. Ele abre ao passar o mouse no computador e ao tocar no celular. O submenu é aplicado por `tools/menu_referencias.py` depois da exportação do Claude Design.
- Recursos interativos: busca global (botão Buscar, tecla `/` ou `Ctrl+K`), glossário com definição ao passar o mouse e link de volta, jornada animada da demanda com reprodução automática, ampulheta das disciplinas agênticas, filtros de normas e referências, degraus e linha do tempo da maturidade.
- Links externos verificados em 30 de novembro de 2026.

## Busca e modelos de linguagem

O site é público e aberto a buscadores e a modelos de linguagem.

- **`<head>` de cada página:** `canonical`, `hreflang`, `og:url`, `og:locale:alternate`, `og:image` com texto alternativo por idioma, `twitter:card` de imagem grande e dados estruturados (JSON-LD `WebPage` com autor e editora).
- **`robots.txt`:** libera todos os robôs, inclusive os de busca e de IA (Googlebot, Bingbot, GPTBot, ClaudeBot, PerplexityBot, Google-Extended e outros).
- **`llms.txt` e `llms-full.txt`:** como parte do conteúdo é montada no navegador e a maioria dos robôs de IA não executa JavaScript, o `llms-full.txt` de cada idioma traz o texto integral já renderizado, com todas as abas expandidas.
- **Três idiomas:** desde dezembro de 2026, as quatro partes existem em português, inglês e espanhol. A versão em vigor por idioma fica em `VERSAO`, em `tools/enderecos_completos.py`.
- **Imagem de compartilhamento:** `site/og-vdse.jpg` (1200x630, JPEG progressivo), com texto que vale nos três idiomas. A fonte é `tools/og/og-vdse.html`: abra no navegador em 1200x630, capture a tela e salve como JPEG progressivo com o mesmo nome.

- **POPs para download:** `tools/gerar_pops.py` lê os seis POPs da página e gera, em `site/procedimentos/downloads/`, um Markdown e um PDF por POP (formato de documento controlado: controle do documento, corpo, histórico de revisões e aprovação) e o pacote `.zip` com os modelos. `tools/procedimentos_pagina.py` põe a licença e os botões de download na página.
- **Faça e Evite:** `tools/faca_evite.py --md <arquivo de pesquisa>` lê o catálogo de casos reais verificados e grava `site/procedimentos/casos.json`; sem `--md`, o script usa o `casos.json` para montar a seção `#faca-evite` dos Procedimentos (síntese por POP, filtros, cards e fontes), o bloco "Casos relacionados" de cada POP, a linha "Por que importa" das dimensões da Maturidade, os casos amplos do Framework e as entradas "Caso" da busca, só em português por enquanto. Os filtros guardam o estado num `<style>` do `<head>`, porque o motor das páginas redesenha o conteúdo e apaga o que um script muda dentro dele.
- **Botões e filtros:** `tools/ux_foco.py` leva a tela até o conteúdo que um botão mudou quando a mudança acontece fora da área visível (por exemplo, o seletor de nível dos Procedimentos e as listas de normas do Playbook).

- **Tradução dos Procedimentos:** a página em português é a matriz. `tools/traduzir_procedimentos.py` monta `en/procedimentos.html` e `es/procedimentos.html` com as tabelas de tradução de `tools/i18n/procedimentos.<idioma>.json` ({texto em português: tradução}; `tools/i18n.py` extrai e aplica os textos). Se um texto novo aparecer em português, o script lista o que falta traduzir; acrescente à tabela e rode de novo. Os casos do Faça e Evite guardam as traduções em `site/procedimentos/casos.json` (campo `i18n`).
- **Integração dos idiomas:** `tools/integrar_idiomas.py` leva às páginas em inglês e espanhol as mudanças da 1.4 (Procedimentos no menu e na busca, botões, links dos POPs na Maturidade, página 404) e grava os nomes traduzidos dos POPs em `tools/pops/nomes_i18n.json`.
- **Revisão da escala de dezembro de 2026:** `tools/escala_dez26.py` acrescentou às dimensões 07 e 08 da escala, nos três idiomas, os 18 detalhamentos que os POPs marcavam como recomendados. Desde então, todos os itens dos POPs são exigidos.
- **Casos de pesquisa posterior:** os 23 casos das lacunas L1 a L8 (C45 a C67) estão em `tools/casos/lacunas-dez26.json`, com as fontes conferidas, e entram no `casos.json` por `tools/faca_evite.py --lacunas tools/casos/lacunas-dez26.json`.
- **Links "↩ voltar" para abas fechadas:** `tools/ancoras_voltar.py` leva à seção certa quando o termo ou a citação está numa aba que não está aberta.

**Ao mudar o conteúdo das páginas**, regenere os arquivos derivados (exige Python e Playwright):

```bash
python tools/traduzir_procedimentos.py       # Procedimentos em inglês e espanhol, a partir da página em português
python tools/integrar_idiomas.py             # idempotente: 1.4 nas páginas em inglês e espanhol
python tools/faca_evite.py                   # idempotente: Faça e Evite nos três idiomas, a partir de site/procedimentos/casos.json
python tools/gerar_pops.py                   # POPs em Markdown e PDF e pacotes .zip, nos três idiomas
python tools/procedimentos_pagina.py         # idempotente: licença e botões de download dos Procedimentos
python tools/menu_referencias.py site        # idempotente: Glossário e Fontes no submenu do livro
python tools/enderecos_completos.py site     # idempotente: links de idioma e metas do <head>
python tools/ux_foco.py site                 # idempotente: botões levam a tela até o que mudaram
python tools/ancoras_voltar.py site          # idempotente: "↩ voltar" para termos em abas fechadas
python tools/gerar_llms_full.py site         # texto integral dos três idiomas
python tools/gerar_descoberta.py             # llms.txt e sitemap.xml
```

## Publicação

- O repositório está ligado a um site do Netlify: cada push na `main` publica a pasta `site/` em produção, sem comando de build.
- Domínio: `vdse.aboutdigital.com.br`, por um registro `CNAME` de `vdse` para o endereço `*.netlify.app` do site, na zona DNS de `aboutdigital.com.br`. O certificado HTTPS é emitido pelo Netlify.
- Para publicar sem o Git, pelo Netlify CLI:

```bash
npx netlify-cli deploy --dir=site            # pré-visualização com URL temporária
npx netlify-cli deploy --dir=site --prod     # produção
```

## Sobre a pasta fonte-claude-design

Os arquivos `.dc.html` são as fontes editáveis do projeto no Claude Design, na versão em português, que é a matriz das versões em inglês e espanhol. Eles dependem do ambiente do Claude Design (por exemplo, os logotipos referenciados em `/_blob/`) e não funcionam publicados diretamente. Servem como cópia de segurança e para futuras edições; o site publicado é sempre o conteúdo de `site/`.

Os ajustes da revisão da versão 1.4 (os itens ◇ como recomendação, a versão 1.4 em português e duas frases reescritas) foram aplicados ao site e a estas fontes por `tools/ajustes_1_4.py`. Ao levar as fontes de volta ao Claude Design, use as desta pasta. Se uma exportação antiga voltar a trazer o texto anterior, rode o script de novo.

## Direitos autorais

**Procedimentos (CC BY-NC 4.0):** toda a parte Procedimentos, ou seja, a página `procedimentos.html`, os seis POPs em Markdown e PDF (`site/procedimentos/downloads/` e `procedimentos/pops/`, nos três idiomas) e os modelos (`procedimentos/templates/`, com as versões em `en/` e `es/`, e `.github/pull_request_template.md`), é licenciada sob [Creative Commons Atribuição-NãoComercial 4.0 Internacional (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br). Pode ser copiada, adaptada e compartilhada para fins não comerciais, com crédito ao autor, link para a licença e indicação das alterações. Para uso comercial, fale com o autor. Os modelos ficaram publicados sob CC BY 4.0 por cerca de uma hora em 1º de dezembro de 2026; desde então, tudo é CC BY-NC 4.0.

**Todo o resto:** o código está aberto para leitura e referência, sem licença de uso livre. Textos, método, imagens e código são © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios, com todos os direitos reservados, como dizem as próprias páginas. Para citar o VDSE, use o nome e o link de [vdse.aboutdigital.com.br](https://vdse.aboutdigital.com.br). Para outros usos, fale com o autor pelo contato indicado nas páginas.
