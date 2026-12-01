# VDSE · Value-Driven Software Engineering

Engenharia de produtos e serviços digitais orientada a valor.
© 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios · Versão 1.3, novembro de 2026.

## Conteúdo do pacote

```
vdse-briefing/
├── netlify.toml               configuração do Netlify (publica a pasta site/)
├── README.md                  este arquivo
├── site/                      o que vai para o ar
│   ├── index.html             Framework, em português (página principal)
│   ├── playbook.html          Playbook para equipes de desenvolvimento e qualidade
│   ├── maturidade.html        Escala de maturidade em engenharia de software
│   ├── en/                    as mesmas três páginas em inglês (EUA)
│   ├── es/                    as mesmas três páginas em espanhol neutro da América Latina
│   └── 404.html               página de erro nos três idiomas, com links para as três partes
└── fonte-claude-design/       fontes editáveis no Claude Design, em português (não publicar)
    ├── Main.dc.html
    ├── Playbook.dc.html
    ├── Maturidade.dc.html
    └── canvas.json
```

## Sobre as páginas

- Cada página HTML é autocontida: estilos, scripts, logotipos e o índice de busca estão embutidos no próprio arquivo.
- A única dependência externa é o Google Fonts (Inter e Source Serif 4). Sem conexão, o navegador usa Arial e Georgia.
- Não há etapa de build, framework, banco de dados nem coleta de dados. A autoavaliação da maturidade roda apenas no navegador e nada é enviado.
- Os links entre as três partes são relativos (`index.html`, `playbook.html`, `maturidade.html`). Os links de idioma (o seletor PT · EN · ES e as tags `hreflang`) usam endereço completo em `https://vdse.aboutdigital.com.br`, como pedem os buscadores.
- Idiomas: português na raiz (`/`), inglês em `/en/` e espanhol em `/es/`. O seletor PT · EN · ES no menu superior leva à mesma página no outro idioma e preserva a seção aberta. Cada página declara `lang` e `hreflang` próprios, e o glossário, as dicas de leitura e a busca são próprios de cada idioma.
- Recursos interativos: busca global (botão Buscar, tecla `/` ou `Ctrl+K`), glossário com definição ao passar o mouse e link de volta, jornada animada da demanda com reprodução automática, ampulheta das disciplinas agênticas, filtros de normas e referências, degraus e linha do tempo da maturidade.
- Links externos verificados em 30 de novembro de 2026.

## Publicação no Netlify

### Opção 1: Netlify CLI (recomendada para o Claude Code)

```bash
cd vdse-briefing
npx netlify-cli login                                  # se ainda não estiver autenticado
npx netlify-cli deploy --dir=site                      # pré-visualização com URL temporária
npx netlify-cli deploy --dir=site --prod               # publicação definitiva
```

Na primeira execução, o CLI pergunta se o site é novo ou existente. Para criar um novo site com nome definido:

```bash
npx netlify-cli sites:create --name vdse-aboutdigital  # ajuste o nome desejado
npx netlify-cli link --name vdse-aboutdigital
npx netlify-cli deploy --dir=site --prod
```

### Opção 2: arrastar e soltar

Abra o painel do Netlify, escolha **Add new site → Deploy manually** e arraste a pasta `site/`.

### Opção 3: repositório Git

Suba a pasta `vdse-briefing/` para um repositório e conecte-o ao Netlify. O `netlify.toml` já indica `site` como diretório publicado e não exige comando de build.

## Ajustes opcionais

- **Fora dos buscadores:** no `netlify.toml`, remova o `#` da linha `X-Robots-Tag`.
- **Acesso restrito:** se o plano do Netlify oferecer proteção por senha, ative-a em *Site configuration → Access & security*.
- **Domínio próprio:** configure em *Domain management* (por exemplo, `vdse.aboutdigital.com.br`).

## Sugestão de instrução para o Claude Code

> Publique a pasta `site/` deste pacote como um novo site no meu Netlify usando o Netlify CLI, com o `netlify.toml` da raiz. Faça primeiro um deploy de pré-visualização, confira se as nove páginas (raiz, `/en/` e `/es/`) e a 404 abrem sem erro no console, e só então publique em produção. Não altere o conteúdo dos arquivos HTML e não publique a pasta `fonte-claude-design/`.

## Publicação em vdse.aboutdigital.com.br (desde 01/12/2026)

Este repositório é ligado a um site Netlify próprio, com deploy a cada push na `main`. O site é público e aberto a buscadores e a modelos de linguagem. Além das páginas do pacote, `site/` traz:

| Arquivo | Para quê |
|---|---|
| `robots.txt` | libera todos os robôs, inclusive os de busca e de IA (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, Bingbot e outros), e aponta o sitemap |
| `sitemap.xml` | as nove páginas, cada uma com as alternativas de idioma |
| `llms.txt` | resumo do VDSE e links das nove páginas para modelos de linguagem (formato llmstxt.org) |
| `og-vdse.jpg` | imagem de compartilhamento (WhatsApp, LinkedIn, Instagram, X, Slack) de todas as páginas |
| `llms-full.txt`, `en/llms-full.txt`, `es/llms-full.txt` | texto integral de cada idioma, já renderizado e com todas as abas expandidas, porque parte do conteúdo das páginas é montada no navegador e a maioria dos robôs de IA não executa JavaScript |

Cada página também ganhou no `<head>`: `canonical`, `og:url`, `og:locale:alternate`, `twitter:card` de imagem grande, `og:image` e dados estruturados (JSON-LD `WebPage` com autor e editora). O texto visível das páginas não foi alterado.

**Imagem de compartilhamento:** `site/og-vdse.jpg` (1200x630, JPEG progressivo) é a mesma para as nove páginas, com texto que vale nos três idiomas; só o texto alternativo muda por idioma. A fonte é `tools/og/og-vdse.html` (com `base.css` e a marca About Digital em negativo, `logo-neg-seta.png`): abra no navegador em 1200x630, capture a tela e salve como JPEG progressivo com o mesmo nome.

**Ao mudar o conteúdo das páginas**, regenere os arquivos derivados (exige Python e Playwright):

```bash
python tools/enderecos_completos.py site      # idempotente: links de idioma e metas do <head>
python tools/gerar_llms_full.py site          # texto integral dos três idiomas
python tools/gerar_descoberta.py              # llms.txt e sitemap.xml
```

**DNS:** no registro.br, a zona de `aboutdigital.com.br` tem um registro `CNAME` de `vdse` apontando para o endereço `*.netlify.app` do site. O certificado HTTPS é emitido pelo Netlify depois que o DNS propaga.

## Sobre a pasta fonte-claude-design

Os arquivos `.dc.html` são as fontes editáveis do projeto no Claude Design, na versão em português, que é a matriz das versões em inglês e espanhol. Eles dependem do ambiente do Claude Design (por exemplo, os logotipos referenciados em `/_blob/`) e não funcionam publicados diretamente. Servem como cópia de segurança e para futuras edições; o site publicado é sempre o conteúdo de `site/`.
