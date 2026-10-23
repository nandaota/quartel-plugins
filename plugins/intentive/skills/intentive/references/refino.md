# Checklist de refino (o crítico)

Destilado dos vetos e aprovações do Fernando. Passe por tudo antes de mostrar qualquer faixa. O `decisoes.md` do projeto e `critico/registro-de-decisoes.md` mandam sobre esta lista.

## Ideia

- A faixa tem uma ideia que vem do conceito da marca, ou é layout de documentação? Informar é o piso; encantar é a meta.
- Comparada com a faixa equivalente da referência da Quartel, na mesma escala, ela ganha em pelo menos um aspecto claro sem perder em nenhum?
- Personalidade e variedade pesam mais que coerência com o sistema. Repetir o logo em variações não conta como conteúdo.
- Trocar a fonte dentro de um layout feito para outra não é propor tipografia.

## Elemento proprietário da marca

- Vale pela raridade. Use onde ele tem função que só ele cumpre (progresso de percurso, revelação, moldura de destino). Em botões, menus, buscas, tags e títulos, vira excesso e empobrece.
- Ajuste a cor dele ao fundo (contraste), mantendo a forma intacta.

## Composição

- Antes de mostrar qualquer peça, passe pelo filtro de `composicao.md` (proximidade, alinhamento, repetição, contraste, hierarquia, respiro, equilíbrio, proporção, forma com intenção).

- A faixa cabe inteira na tela de referência (1920×920) e em 1440×900. Nada cortado em cima ou embaixo, nada estourando a altura.
- Formatos diferentes não dividem a mesma linha (post 4:5 e story 9:16 em seções separadas).
- Em duas colunas, o texto define a medida: coluna estreita aproxima os blocos e centraliza o conjunto. Elemento de apoio (ícone) não vira protagonista.
- Elementos empilhados com bordas alinhadas (larguras iguais) leem como refino.
- Escala generosa; poucos elementos, grandes.

## Telas e aparelhos

- Marca consolidada: interface sóbria, poucos números grandes, tipografia com peso editorial, cor de destaque só como sinal. Sem cara de startup (cards flutuantes, gradiente chapado, ícones em excesso).
- Aparelho em contexto real e desejável, de frente. Se a tela é do sistema real do cliente, ela não muda: refine só o entorno.
- Não invente aplicações que o cliente não tem (selo, adesivo, peça nova) sem pedir.
- A sequência por marca não se repete igual: dê a cada marca uma abertura com a voz dela.

## Detalhes que a Quartel cobra

- Pedido de ajuste pontual (cor, um elemento): mude só aquilo. Preserve composição, caimento e layout do original; não reinterprete a peça.

- Logos lado a lado com o mesmo tom e tamanho de leitura confortável.
- Desenho e o texto que o explica alinhados na mesma coluna.
- Fundo gráfico que termina sob um logo: degradê, nunca corte seco.
- Paleta com área generosa e códigos legíveis (RGB, CMYK, HEX), sem itálico.
- Peça de comunicação não é "foto + fundo + um elemento": empilhe formas da marca como máscara, foto em duotom da paleta, pessoa recortada saindo da forma, texto em camadas, padrão e faixa de informação. Pessoa protagonista e grande.
- Peça de comunicação de exemplo leva imagem de contexto (foto do assunto); o elemento da marca ampliado sozinho confunde. Assinatura discreta, bem menos que metade da largura da peça.
- Apresentação animada pela rolagem não começa parada: a primeira tela já é movimento.
- Post de rede social: o perfil já assina; não repita o logo dentro da arte. Avatar com o símbolo grande, dentro da forma clara da marca.
- Fundo chapado ou degradê simples pede um elemento da marca (símbolo expandido como marca d'água, anéis) para não ficar seco.
- Peças lado a lado com escala de leitura parecida (ícone de app não domina o card ao lado de um mockup pequeno).
- Parágrafo de apoio leve: peso fino e corpo contido; negrito só no trecho-chave, em peso médio.
- Texto pequeno dentro de imagem gerada (tagline, letreiro de tela) sai embaralhado: confira ampliado e corrija em vetor sobre a imagem, na perspectiva, em vez de pedir de novo ao modelo (que reenquadra a foto).
- Para tirar ou trocar um elemento de peça existente, use o arquivo-fonte (ocultar camada no .ai e exportar) antes de reconstruir. Se reconstruir, compare lado a lado com o original antes de mostrar: escala da foto, cor de fundo, tamanho e centro do símbolo, versão correta do logo (ex.: a versão branca ou a colorida, conforme o original), faixas ou emendas.
- Ordem dentro de cada marca: abertura, marca e defesa (logo, variações, conceito, paleta), depois aplicações. Agrupe as aplicações pelo tom (ex.: sóbrio antes de evento).
- Tela de sistema ou site que chegou em imagem de baixa resolução: refaça em HTML fiel ao original (tela por cima da foto do aparelho; dedos e reflexos recortados do PSD por cima), com animação sutil.
- Símbolo dentro de círculo (avatar, ícone): recorte o viewBox no contorno real do desenho antes de centralizar; margem desigual do export desloca o símbolo. Símbolo grande no círculo (~64%).
- Faixas coladas: uma sessão termina onde a outra começa. Ao recortar pranchetas, confira a primeira e a última linha de cada imagem (sem tarja cinza, sem linha escura).
- Paleta com faixas altas, verticais e generosas; faixa baixa parece espremida.
- Logo em mockup de tecido precisa da textura e da dobra do tecido; vetor chapado sobre foto fica artificial. Na dúvida, mantenha o mockup original.

## Fotografia

- Gera desejo? Ponto marcante, luz bonita. Rua comum com gente andando não vende viagem.
- A série parece de um mesmo ensaio (tratamento de cor único)?
- Texto nunca sobre rosto ou cabeça; elemento gráfico nunca cobre boca ou olhos.
- O casting tem o tom certo para a marca e cobre o escopo do negócio.

## Tipografia e texto

- Títulos com quebra pensada (às vezes três linhas compõem melhor que duas).
- Texto de faixa interpreta, não descreve o que o olho já vê.
- Nada de etiqueta em caixa alta com espaçamento, sublinhado de link, ou destaque de uma palavra só por hábito.
- Contorno/traço com espessura constante (sem escalar com o desenho).

## Texto sem cara de IA

Adaptado de `blader/humanizer` (MIT), que se apoia no guia "Signs of AI writing" da Wikipedia. Vale para todo texto: apresentação, post, legenda, manifesto, documento e as respostas a quem usa.

**Regra absoluta: nunca usar travessão (— ou –) em frase.** Use vírgula, ponto, dois-pontos, parênteses, ou reescreva a frase. Nas palavras do Fernando: "Textos de ia sempre tem o travessão e virou uma característica mto comum para ver de forma facil se um texto foi escrito por ia. (...) 99% das pessoas não usam o travessão. Quero deixar a regra de nunca usar." Intervalos também sem traço: "100 a 200 ms", "1 ou 2 perguntas".

Os cinco vícios mais fortes (um só já justifica reescrever):

| Vício | Com cara de IA | Direto |
|---|---|---|
| "Não é X, é Y" | "Não é só um app, é uma nova forma de viajar." | "Um app de roteiros feitos por quem mora na cidade." |
| Frase de efeito no fim | "E isso muda tudo." / "Simples assim." | Termine no último fato concreto |
| Ditado que soa profundo | "No fundo, o que importa é a conexão." | Diga a afirmação específica |
| Preparação antes do ponto | "Vamos lá." / "A verdade é que..." | Comece pelo ponto |
| Discutir com ninguém | "Não se trata apenas de estética..." | Tire a objeção que ninguém fez |

Também reescreva:
- **Trio forçado:** três adjetivos ou três exemplos só pelo ritmo. Use quantos o sentido pede.
- **Importância inflada:** "um marco", "um novo capítulo", "revolucionar", "elevar a outro patamar". Fique no fato.
- **Palavras de IA em português:** potencializar, alavancar, jornada (fora do sentido literal), ecossistema (quando não é o nome do negócio), vale ressaltar, nesse sentido, mais do que isso, em um mundo onde, quando o assunto é, sem dúvida, verdadeiramente, robusto, sinergia.
- **Rodeio no lugar de "é" e "tem":** "atua como", "se configura como", "conta com". Prefira "é" e "tem".
- **Frases que começam igual** em sequência, e negrito como enfeite.

**Exceções:**
- **Texto aprovado do cliente é intocável** (slogan, tagline, copy de site e de post já aprovados). Se tiver travessão ou um desses vícios, aponte em uma linha e deixe a direção decidir.
- **Antítese e trio em slogan ou título valem quando são escolha,** não hábito. "Não é curso. É acompanhamento." é recurso de publicidade. O teste: o texto perde força sem a figura? Se não perde, reescreva.

Não invente para soar humano: nome, número, data ou citação só vêm do briefing ou de quem usa.

## Imagem em largura total

- Só ocupa a largura toda da tela a imagem que tem resolução e nitidez para isso (2× a largura exibida é o ideal). Mockup com detalhe pequeno ou fonte suave entra centralizado, menor, com uma cor da identidade de fundo fazendo moldura: fica mais elegante do que esticado.

## Fidelidade

- Logo vetorial do arquivo original, proporções exatas (barra, botão, furo do botão). Amplie e confira.
- Paleta só com as cores aprovadas (e atualizada se a direção mudar).
- Contraste técnico é referência, não veto. Com cores da paleta do cliente, use a combinação mesmo abaixo do índice (ex.: off-white sobre o rosa de um cliente, 1,9:1, aprovado). Não escureça nem troque a cor por conta própria; se a leitura parecer realmente comprometida, aponte em uma linha e deixe a direção decidir.
- Em ampliação, procure: furo do botão deslocado, preenchimento faltando, camadas na ordem errada (escurecimento por baixo da foto), texto ilegível sobre foto clara.

## Entrega

- Diga em poucas linhas o que mudou e onde ainda não supera a régua. Uma ou duas perguntas no máximo, com recomendação.
- Registre a decisão com as palavras de quem decidiu e o aprendizado geral.
