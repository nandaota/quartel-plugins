# Fundamentos de design (técnica a serviço do refino)

Técnicas consagradas, filtradas para o Intentive. Adaptado de `cuellarfr/design-skills` (licença MIT, © 2026 Carlos C.), que por sua vez se apoia em Cooper (About Face), Saffer (Microinteractions), Lichaw (The User's Journey), Nielsen, Laws of UX, Kalbach e Ulwick (Jobs to Be Done), Levy (UX Strategy), Kim & Mauborgne, Brad Frost e Kholmatova.

**O que ficou de fora de propósito:** qualquer padrão visual "seguro" (paleta cinza com um acento, fonte Inter, cantos e sombras padrão de biblioteca, Stripe/Linear/Apple como modelo). Isso puxa para o template. A identidade do cliente e o checklist de `refino.md` mandam sempre; estes fundamentos explicam e reforçam, nunca substituem o gosto da Quartel.

Índice: 1. Arco narrativo · 2. Movimento · 3. Telas e sites · 4. Estratégia para o Brand DNA · 5. Design system para o Figma

---

## 1. Arco narrativo (apresentações, sites, carrosséis)

As pessoas julgam uma experiência pelo **ponto alto** e pelo **fim** (regra do pico-fim, Kahneman); a média pesa pouco. Isso explica por que a apresentação de referência da Quartel (um app de mobilidade) funciona: a capa só insinua, a rota cria tensão, o logo "liga" no pico, e o fechamento responde à capa.

| Ponto do arco | Na apresentação | Pergunta de projeto |
|---|---|---|
| Exposição | Capa: o mundo da marca, sem revelá-la | Dá vontade de rolar? |
| Incidente | Manifesto: o problema ou desejo do público | A frase toca em algo real? |
| Ação crescente | Conceito em rota, elementos da identidade | Cada faixa avança, ou só soma? |
| Clímax | A revelação (o logo completo, o gesto proprietário em ação) | Qual é o momento que vão lembrar? |
| Ação decrescente | Aplicações: a marca vivendo no negócio | A sequência segue o negócio? |
| Fim | Fechamento que responde à capa | O fim é desenhado ou só acaba? |

Como usar: antes de montar uma apresentação ou um site, escreva o arco em uma linha por ponto. Invista desproporcionalmente no clímax e no fim. Um pouco de atrito antes do clímax (suspense, revelação gradual) aumenta o impacto; não elimine toda tensão. Num carrossel, o mesmo arco em três quadros: convite, desenvolvimento, chegada.

## 2. Movimento

Todo movimento precisa cumprir uma de quatro funções; se não cumpre, sai.

| Função | Uso | Duração típica |
|---|---|---|
| Resposta | confirmar uma ação (botão, interruptor) | 100 a 200 ms |
| Orientação | mostrar de onde veio e para onde vai | 200 a 400 ms |
| Foco | levar o olho ao que mudou | 150 a 300 ms |
| Encanto | personalidade da marca, celebração | 300 a 600 ms; com parcimônia |

- **Assimetria:** entra mais devagar, sai mais rápido.
- **Encenação:** um movimento por vez; se vários elementos entram, escalone de 50 a 100 ms, o mais importante primeiro.
- **Curvas:** entrada desacelera (`cubic-bezier(0,0,.2,1)`), saída acelera (`cubic-bezier(.4,0,1,1)`), deslocamento em tela usa curva padrão (`cubic-bezier(.2,0,0,1)`). Leve ultrapassagem (2 a 5%) só onde a marca é lúdica (um logo de interruptor); zero em marcas sóbrias.
- **Na apresentação**, movimento atrelado à rolagem (a pessoa controla o ritmo) vale mais que animação por relógio. Respeite `prefers-reduced-motion`.

## 3. Telas e sites (desdobramentos e faixas de app)

**Postura do produto** (Cooper): define a densidade.

| Postura | Atenção | Resposta de design |
|---|---|---|
| Soberana | horas, foco total | denso, cores contidas, atalhos |
| Transitória | segundos a minutos | óbvio, claro, poucas opções, lembra escolhas |
| De fundo | nenhuma | invisível; aparece só quando importa (notificação) |

Um app de mobilidade é transitório no uso e de fundo nas notificações; um painel de gestão de parceiros seria soberano.

**Estados:** toda peça interativa tem estados; uma tela de apresentação mostra o estado mais expressivo, mas o desdobramento real precisa de todos: padrão, foco, pressionado, desabilitado, carregando, vazio, erro, sucesso, selecionado. Estado vazio orienta e convida a agir; nunca fica em branco.

**Microinteração** = gatilho → regras → resposta → repetição. Traga a informação para o gatilho (o contador no ícone, o progresso na barra). Personalidade da marca mora na resposta, com moderação.

**Leis de UX que mais pesam em telas de marca:**
- *Hierarquia visual:* a ação principal é o elemento mais forte; nada compete com ela.
- *Proximidade e região comum:* o que é relacionado fica junto e contido.
- *Von Restorff:* o que importa se destaca; se tudo se destaca, nada se destaca.
- *Hick:* poucas escolhas por vez (5 a 7 no máximo, com filtro).
- *Fitts:* alvos de toque com pelo menos 44 px.
- *Gradiente de meta e Zeigarnik:* mostrar progresso motiva a concluir (a barra dos 3,6 km).
- *Jakob:* padrões conhecidos onde a função é comum; invenção só onde a marca ganha com ela (e o Fernando vetou o conector como forma de tudo).
- *Teste dos 5 segundos:* olhando 5 s, dá para dizer o que é a tela e o que fazer? Se não, a hierarquia falhou.

**Esforço desnecessário** (excise): para cada passo, pergunte se ele avança o objetivo da pessoa. Se não, elimine, automatize ou esconda.

Textos de interface: use a skill `ux-copy`. Acessibilidade (contraste, foco, alvos): `accessibility-review`. Ambas já estão disponíveis no Claude Code.

## 4. Estratégia para o Brand DNA (entrada 0 e 1)

Antes de desenhar, entenda que "trabalho" o público contrata a marca para fazer (Jobs to Be Done). Use as respostas para encontrar a ideia central, não para preencher planilha.

- **Trabalho principal:** verbo + objeto, sem citar produto ("descobrir a cidade como quem mora nela"). Mais o **trabalho emocional** ("sentir-se bem-vindo") e o **social** ("ser visto como quem conhece o lado B"). A identidade visual fala sobretudo com os dois últimos.
- **Circunstâncias** importam mais que demografia: quando, onde, com quem, em que estado emocional.
- **Concorrentes de verdade:** diretos, indiretos e os que resolvem o mesmo trabalho de outro jeito (o amigo que mora lá, o guia impresso, o Instagram). Olhe a linguagem visual de cada um para saber o que evitar.
- **Quatro ações** (Kim & Mauborgne) sobre a linguagem do setor: o que **eliminar** (clichês visuais do segmento), **reduzir**, **elevar** muito acima do padrão, e **criar** que ninguém fez. O "criar" costuma virar o elemento proprietário.
- **Frase de posicionamento** em uma linha: "Para [público] que [trabalho], [marca] é [categoria] que [diferencial]. Diferente de [alternativa], [vantagem]." Se precisar de um parágrafo, ainda não está claro.

Registre isso no `brand-dna.md` do projeto, junto das tensões e da ideia central.

## 5. Design system para o Figma (etapa 3)

O Figma é a peça de produzir: precisa deixar o designer e o cliente desdobrarem sem quebrar a identidade.

- **Duas camadas** (Kholmatova): padrões **funcionais** (o que se usa: botão, card, cabeçalho, cartaz) e **perceptivos** (como se sente: cor, tipografia, espaçamento, movimento, voz). Documente as duas.
- **Variáveis em três níveis:**
  1. **Base:** os valores crus da marca (`azul #4A8BFF`, `bricolage-bold`, escala de espaços).
  2. **Semântico:** a intenção (`cor-acao-principal → azul`, `cor-fundo-padrao → off-white`, `titulo-display → bricolage-bold 64`). Peças usam só este nível.
  3. **Componente** (opcional): `cartaz-cor-fundo`, `botao-raio`.
  Nomes descrevem propósito, não valor (`cor-destaque`, não `rosa`); trocar a paleta, como o marrom pelo roxo, vira uma mudança só.
- **Hierarquia de componentes** (Atomic Design) como organização, não como ordem de trabalho: elementos mínimos (logo, cor, tipo, ícone) → componentes (etiqueta, botão, assinatura) → blocos (cabeçalho de post, rodapé de cartaz) → modelos (post 4:5, story, cartaz A2) → peças com conteúdo real.
- **Inventário antes de construir:** liste o que a apresentação aprovada já usa (cores, tamanhos de texto, raios, espaçamentos, formatos); consolide duplicatas; só então crie as variáveis.
- **Modelos de desdobramento** são o entregável mais útil: post, story, cartaz, capa de destaque, assinatura de e-mail, cada um com regras de uso da marca e do elemento proprietário.
- Contraste: meça as combinações de cor da paleta que levam texto e anote no design system, como referência. Não é veto (ver `refino.md`, Fidelidade).
