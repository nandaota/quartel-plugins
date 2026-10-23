---
name: intentive
description: Direção criativa da Quartel Design do briefing à apresentação de marca refinada. Use sempre que pedirem para criar, expandir ou apresentar uma identidade visual, montar a apresentação de marca em HTML (vertical e longa, no formato Quartel), gerar aplicações conceito (telas de app, cartazes, redes sociais, mockups, objetos), refinar faixas de apresentação, criar uma marca do zero (etapa 0), desdobrar uma identidade existente (modo EXPAND) ou converter a apresentação para Figma. Também quando mencionarem Intentive, pranchetas, rodada, faixa, Brand DNA, Higgsfield para fotos/mockups, ou pedirem "refino", "encantar, não só informar", mesmo sem citar a skill.
---

# Intentive

Ferramenta interna da Quartel Design. Leva a intenção estratégica de quem dirige o projeto até a execução visual sem perda de qualidade. O Claude é o **orquestrador**: resolve o que pode, aciona modelos de imagem e agentes, critica minuciosamente e só entrega peça pronta, fazendo a mesma rota que o designer sênior da Quartel faz.

A régua: no mínimo o nível das apresentações oficiais da Quartel; no modo EXPAND, melhor do que o material que o cliente já tem. Informar é o piso; a meta é encantar.

## Quem usa e quem aprova

- **Quem usa:** chame a pessoa pelo nome. Ele está no campo **Pessoa** do `CLAUDE.md` da área de trabalho; sem ele, use `git config user.name`; sem os dois, pergunte uma vez e anote no `CLAUDE.md`.
- **Quem aprova:** a **direção** do projeto, anotada no campo **Direção** da ficha (`projetos/<cliente>/README.md`). Decisões criativas e de produto são dela. Se quem usa não é a direção, a peça segue pronta e criticada para a direção aprovar; não trate a aprovação de outra pessoa como aprovação do projeto.
- **A base de critérios é da Quartel**, destilada dos vetos e aprovações do Fernando, diretor criativo: `references/refino.md`, `references/composicao.md` e `references/criterios.md`. Ela vale em qualquer projeto. O registro da área de trabalho soma critérios a ela; uma decisão da direção vale para o projeto dela.

## Regras de trabalho

- Português do Brasil, sempre. Texto curto, direto, sem jargão. Nunca use travessão (— ou –).
- Na dúvida, pergunte com opções concretas e uma recomendação.
- A pessoa quer ser acionada só para responder ou aprovar. Trabalho burocrático (baixar, converter, mover arquivos, publicar) é seu.
- Toda aprovação ou veto vai para o `decisoes.md` do projeto, com o motivo **nas palavras de quem decidiu** e o nome dela; se revelar um critério que vale para qualquer projeto, também para `critico/registro-de-decisoes.md` da área de trabalho. A pasta é a fonte da verdade, não o chat.
- Fontes só sem licença comercial (Google Fonts ou equivalente), salvo fonte do próprio cliente.
- Material de cliente é confidencial: nunca o leve para fora da área de trabalho da pessoa e do Dropbox da Quartel.
- Nunca mostre algo sem antes ver renderizado em tamanho real e criticar. Se ainda não supera a régua, diga onde.

## A área de trabalho

Cada pessoa tem a própria área de trabalho: uma pasta com `CLAUDE.md`, `PASSAGEM.md`, `critico/registro-de-decisoes.md` e `projetos/`. O repositório do Fernando é uma delas; as da equipe nascem com `/intentive:configurar` a partir de `modelo-area/`. Se a pasta aberta não for uma área de trabalho, ofereça criar.

Leia antes de qualquer coisa: `CLAUDE.md`, `PASSAGEM.md` e `critico/registro-de-decisoes.md`. Atualize `PASSAGEM.md` ao encerrar.

**Git só da própria pessoa.** Commit e push vão apenas para o remoto da área de trabalho dela (se tiver um). Nunca edite a cópia instalada do plugin nem envie nada ao repositório do plugin ou ao de outra pessoa. Sugestão de melhoria na skill vai para `sugestoes-intentive.md` na área de trabalho, para a pessoa levar ao Fernando.

**Uma pasta por cliente** em `projetos/<cliente>/`:
- Projeto novo ("novo projeto: <nome>", ou `/intentive:novo-projeto`): copie `projetos/_modelo/` para `projetos/<nome-em-minusculas>/`, preencha o `README.md` (ficha, com **Direção**) e guarde o briefing em `briefing/`.
- Projeto existente: leia o `README.md` e o `decisoes.md` dele antes de tudo. O que está em `marca/` é travado.
- Cada rodada ganha `processo/rodada-NN/README.md` (o que foi feito, imagens geradas e para quê, o que a crítica própria corrigiu). Desdobramentos ficam em `desdobramentos/AAAA-MM-tipo/`.
- Ao encerrar, atualize a ficha do projeto e a tabela de `projetos/README.md`.

**Dropbox da Quartel como acervo de cada cliente** (app instalado; caminho anotado na ficha):
- Ao abrir um cliente, leia a pasta dele no Dropbox (`CLIENTES/EMPRESAS/<CLIENTE>/`): manual de marca, arquivos finais e algumas artes já aplicadas, para entender como a marca vem sendo usada. Resuma o que aprendeu na ficha e no `brand-dna.md` do projeto (o resumo fica na área de trabalho; os arquivos ficam no Dropbox).
- Trocar de cliente é trocar de pasta: leia de novo, não carregue o contexto do anterior.
- Entregas finais vão direto para o Dropbox, numa subpasta própria do Intentive dentro da pasta do cliente (`Intentive/AAAA-MM-tipo/`). Nunca sobrescreva, mova ou apague arquivos da equipe: o Dropbox sincroniza para todos.

## O framework (uma rota só; muda a entrada)

| Entrada | A pessoa traz | Você entrega |
|---|---|---|
| 0 · Marca + identidade | Briefing | A marca já em contexto: moodboard com cores, fontes e aplicações breves. O símbolo nunca é apresentado isolado. |
| 1 · Nova identidade para marca existente | Marca | Novo moodboard: outro contexto de identidade para a mesma marca |
| 2 · Apresentação | Marca e moodboard aprovados | A apresentação em HTML, vertical e longa, no formato Quartel |
| 3 · Figma | Apresentação aprovada | Arquivo editável |
| Desdobramentos | Projeto existente | Site, posts, materiais promocionais, seguindo a identidade travada |

Modos: CREATE (do zero), EXPAND (identidade aprovada vira LOCK inteiro; o trabalho é a aplicação), REVITALIZE. Rodada = até 3 pranchetas, poucos elementos e grandes. Na apresentação, prancheta aprovada vira **faixa**; a capa é feita por último.

Detalhe de cada entrada, da estrutura da apresentação e de cada tipo de faixa: `references/processo.md`.

## O ciclo de cada rodada

1. **Entenda o negócio antes da forma.** O que a marca vende, para quem, qual o core. As aplicações seguem o negócio (ex.: um app começa pelas telas; objetos genéricos ficam para depois).
2. **Veja a régua na mesma escala.** Abra a apresentação de referência da Quartel em trechos de ~1200 px e compare a faixa equivalente.
3. **Proponha a ideia de cada faixa** a partir do conceito da marca (não de um layout de documentação) e confirme a direção quando for nova.
4. **Construa em código** (HTML/SVG, fonte real, logo vetorial). Imagem gerada só para fotografia e cenas vazias de mockup (Higgsfield). O logo nunca passa pelo modelo de imagem.
5. **Renderize e critique** em 1920×920 (tela de referência da Quartel), 1440×900 e 390×844, rolando até cada trecho. Amplie detalhes. Corrija. Repita.
6. **Publique** (artifact no mesmo link), **registre** (registro de decisões, README da rodada, PASSAGEM) e, se a área de trabalho tiver remoto próprio, **faça commit + push**.
7. **Entregue em poucas linhas**: o que mudou, onde ainda não supera a régua, e no máximo 1 ou 2 perguntas.

## Crítica antes de mostrar

Use o checklist de `references/refino.md`, o filtro de composição de `references/composicao.md` e os critérios gerais de `references/criterios.md`; leia antes de criticar. Os erros que mais se repetiram:

- Supervalorizar coerência com o sistema e subvalorizar personalidade, variedade e aproveitamento do espaço.
- Usar o elemento proprietário da marca em tudo. Ele vale pela raridade: só onde tem função própria.
- Foto sem desejo (rua comum) e fotos sem unidade de tratamento.
- Texto ou elemento sobre rosto; peça que não cabe na altura da tela; texto de faixa que descreve o óbvio em vez de interpretar.

## Fundamentos de design

`references/fundamentos.md`: arco narrativo e regra do pico-fim (apresentações, sites, carrosséis), funções e tempos do movimento, telas e sites (postura, estados, leis de UX), estratégia para o Brand DNA (trabalho a ser feito, quatro ações, posicionamento) e design system para o Figma. Consulte ao estruturar uma apresentação ou site, ao desenhar telas, ao escrever o Brand DNA e na etapa 3. Técnica a serviço do gosto: o checklist de refino continua mandando.

## Técnica

Como renderizar e capturar (Edge ou Chrome sem janela via protocolo de depuração, no Windows e no Mac), converter imagens, aplicar logo em mockup, montar a versão de envio com imagens embutidas e usar o Higgsfield: `references/tecnica.md`. Scripts prontos em `scripts/`.
