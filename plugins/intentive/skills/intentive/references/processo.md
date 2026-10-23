# Processo e estrutura da apresentação

## A apresentação como página

- Uma página HTML vertical e longa, no formato das apresentações da Quartel (Marvel). Cada prancheta aprovada vira uma faixa de largura total.
- Uma ideia por faixa, grande. Movimento só onde encena o conceito da marca (de preferência atrelado à rolagem, não a relógio).
- Ritmo: alterne fundos (escuro, cor chapada, off-white) e tipos de peça (comunicação, objeto, tela).
- Repetição com função: um gesto aprovado pode voltar como refrão (ex.: a linha fina da abertura que reaparece no carrossel).
- O fechamento responde à capa.
- Não há estrutura fixa; a extensão varia com o cliente e o segmento.

## Arco antes das faixas

Antes de montar, escreva o arco da apresentação (exposição, incidente, ação crescente, clímax, fim) em uma linha por ponto e decida qual é o momento que vão lembrar. Ver `fundamentos.md` §1.

## Sequência de referência (apresentação aprovada de um app de mobilidade)

1. **Capa:** só um spoiler: a marca inteira sem peso (ex.: o wordmark em contorno fino no céu de uma foto), nunca a revelação. Nada sobre as pessoas.
2. **Manifesto + conceito em rota:** a explicação da marca percorre um caminho que se desenha na rolagem e termina no logo, que "liga".
3. **Elemento proprietário em ação:** ex.: barra elástica presa na tela, esticando até cada destino e virando janela para a foto.
4. **Variações de cor:** com texto interpretativo (o que a variedade representa), não descritivo.
5. **Tipografia:** a fonte composta numa peça própria da marca (ex.: a frase dentro da estrada que é a barra do logo), com etiquetas simples e ficha técnica curta.
6. **Paleta:** composição própria (ex.: barras proporcionais ao uso saindo da borda), com HEX/RGB e cópia ao toque.
7. **Aplicações, na ordem do negócio:** para um app: telas → ícone e notificação → cartazes na rua → mídia exterior → parceiros/ponto de venda → redes sociais (feed em carrossel + stories) → destinos/cidades em tipografia → objetos.
8. **Fechamento:** o logo em gesto final (ex.: estica até a borda guardando a foto da capa) + frase da marca.

## Tipos de faixa e como fazer bem

- **Telas de app:** em código, dentro de moldura de celular, medidas relativas à tela (cqw). Componentes têm forma de componente (botão, busca, filtro, menu, tag). O elemento proprietário entra só onde tem função própria (ex.: barra de progresso do percurso). Conteúdo real e específico (nomes de lugares, horários, km).
- **Mockups de rua/objeto:** o Higgsfield gera a cena vazia em vista frontal (tapume, abrigo de ônibus, porta de vidro, sacola, moletom); a peça é HTML por cima, com o logo vetorial. Devolva luz e textura da foto à peça (multiply no papel/tecido, reflexo no vidro, brilho no painel luminoso).
- **Redes sociais:** feed e stories em seções separadas, cada um na moldura da plataforma (cabeçalho, ações, indicador do carrossel, legenda; barras e campo de resposta nos stories). Carrossel pode ter um fio condutor que atravessa os quadros. Depoimento sempre com rosto/foto de perfil. Um toque de cor por peça (trecho-chave, botão de ação). Avatar com a cor principal e o símbolo.
- **Cidades/destinos em tipografia:** foto dentro das letras e, se ajudar, estendida por um elemento da marca até a borda.
- **Cartazes:** a foto lidera (sangrada, grande); o logo assina. Curadoria de destino: o ponto mais desejável do lugar, com boa luz.
- **Mídia exterior com chamada para app:** inclua o caminho de ação (QR code). Ajuste a cor do conector ao fundo para manter contraste.

## Fotografia

- Gere com GPT Image 2.5 no Higgsfield, qualidade alta, 2k. Prompts: "ultra realistic, cinematic, premium travel/lifestyle editorial, 35mm", luz bonita (golden hour, manhã), sem texto, sem logos, rostos naturais e visíveis.
- Curadoria: desejo antes de tudo (pontos marcantes), cobrir todo o escopo do negócio (dia e noite), e casting com o tom certo (simpático e amistoso; comunidade representada com naturalidade, sem caricatura).
- Unidade: aplique um tratamento único de cor a toda a série (filtro CSS comum), como um ensaio do mesmo fotógrafo.
- Composição pensando no layout: deixe área de céu/chão para texto; rostos no terço superior quando houver título embaixo.

## Entrada 0 (marca + identidade)

Briefing → Brand DNA (leitura estratégica, trabalho que o público contrata a marca para fazer, concorrentes, quatro ações e frase de posicionamento: ver `fundamentos.md` §4; depois tensões e ideia central) → três caminhos de marca, **cada um já num moodboard**: símbolo/logo construído em vetor, cores, fontes e duas ou três aplicações breves que dão contexto ao conceito. A direção escolhe e refina → o caminho aprovado vira a identidade travada em `marca/`. Um conceito forte pode parecer fraco isolado; o moodboard é o que permite aprová-lo. O logo final nunca vem de modelo de imagem. Critique contra o genérico: limpeza sem ponto de vista é genérico.

## Entrada 1 (nova identidade para marca existente)

A marca é LOCK. Proponha novos contextos de identidade (atmosfera, cor de apoio, tipografia, fotografia, grafismos derivados da forma da marca), cada um num moodboard. Compare com o material atual do cliente: só vale se for melhor.

## Desdobramentos (site, redes, promocional)

Leia a ficha, `decisoes.md`, `marca/` e a apresentação aprovada. A linguagem já validada é a régua: mesmos critérios de foto, uso pontual do elemento proprietário, tipografia. Uma pasta por demanda em `desdobramentos/AAAA-MM-tipo/`.
## Etapa 3 (Figma)

O HTML é a peça de encantar; o Figma é a de produzir. Monte variáveis em três níveis (base, semântico, componente), faça o inventário do que a apresentação usa antes de construir e entregue modelos de desdobramento (post, story, cartaz). Ver `fundamentos.md` §5. Movimento não atravessa. Fontes do Google já existem no Figma. Recrie as faixas como frames editáveis com componentes nomeados.
