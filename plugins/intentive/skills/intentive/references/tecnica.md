# Técnica

No Windows: PowerShell 5.1, Edge instalado e, se houver, Python 3 (com `PYTHONUTF8=1`). Git em `C:\Program Files\Git\cmd` (adicione ao PATH na sessão se preciso).

No Mac: Chrome, Python 3 do sistema e `sips`. Os scripts têm versão Mac com os mesmos parâmetros:

```bash
python3 scripts/cdp.py --page <arquivo.html> --name <prefixo> --w 1920 --h 920 --ys "0,#secao+300,#el%0.5" --wait 1500
python3 scripts/cdp.py --page <arquivo.html> --name <prefixo> --w 390 --h 844 --mobile 1 --ys "#secao"
zsh scripts/jpg.sh "<png ou curinga>" <pasta> 2000 82
python3 scripts/envio.py --page <html>
```

As capturas vão para `$INTENTIVE_SHOTS` ou, sem ela, para a pasta temporária do sistema (`intentive-shots`).

## Illustrator (Mac, quando o cliente entrega .ai)

- Com o Illustrator aberto, rode ExtendScript: `osascript -e 'with timeout of 1200 seconds' -e 'tell application "Adobe Illustrator" to do javascript (POSIX file "x.jsx" as alias)' -e 'end timeout'`. Arquivo grande demora (1,1 GB ≈ 2 min para abrir).
- Liste `pageItems` e `textFrames` (tipo, posição, fonte, cor, conteúdo) para mapear faixas e textos; grave com `f.lineFeed = "Unix"`.
- Exporte cada logo/variação como SVG: crie uma prancheta temporária no retângulo, esconda imagens e fundos maiores que o recorte, `exportFile` com `ExportOptionsSVG` (`fontType = OUTLINEFONT`, `artboardRange`), remova a prancheta. Depois tire `<image>` e fundos que sobrarem.
- Fotos e mockups: recorte dos PNGs exportados em alta (`swift` + CoreGraphics, sem Python extra) e salve JPG 2400 px.

## Modelos e economia de uso

Decisão do Fernando (2026-10-04): economizar no braçal, nunca na leitura que garante continuidade.

| Tarefa | Como |
|---|---|
| Construção (apresentação, peça ou faixa nova, revisão de arco) | Modelo principal, leitura completa da página: continuidade, narrativa e transições dependem dela |
| Ajuste pontual (cor, alinhamento, texto de uma faixa) | Ler e editar só o trecho; capturar só a faixa afetada, em escala menor. Modelo leve só se a qualidade se mantiver |
| Burocrático (pastas, git, converter imagens, versão de envio, atualizar docs) | Agente com `model: "haiku"` ou `"sonnet"`, com instrução fechada e caminhos exatos |
| Imagem | Higgsfield (não consome o limite do Claude) |

- Não terceirizar código nem design para Gemini ou GPT: perde o contexto das decisões e leva material confidencial para fora.
- Fable: só com plano ou créditos que o cubram, e depois de um teste A/B cego com a direção.
- Crítica final antes de mostrar continua em tamanho real (1920×920, 1440×900, 390×844), seja ajuste ou construção.

## Ver a página em tamanho real

O painel de navegador do app é pequeno demais para julgar refino. Use `scripts/cdp.ps1`: abre o Edge sem janela pelo protocolo de depuração, rola até cada posição e captura.

```powershell
& scripts\cdp.ps1 -page <arquivo.html> -name <prefixo> -w 1920 -h 920 -ys "0,#secao+300,#el%0.5" -wait 1500
& scripts\cdp.ps1 -page <arquivo.html> -name <prefixo> -w 390 -h 844 -mobile 1 -ys "#secao"
```

- `-ys`: posições separadas por vírgula. `1200` (px), `#id+300` (topo da seção + px), `#id%0.5` (fração do trecho rolável de uma seção presa na tela).
- Salva PNGs ao lado do script; leia com a ferramenta de leitura de imagem. Para conferir detalhes, recorte e amplie com System.Drawing.
- Sempre capture 1920×920, 1440×900 e 390×844.
- Para ver a régua (imagem longa da Quartel no Marvel), sirva uma página com `<img style="width:1200px;margin-top:-Npx">` e capture em trechos.

## Imagens

- `scripts/jpg.ps1 -src <png ou curinga> -dst <pasta> -w 2000 -q 82` converte para JPG redimensionado. Na página, 1000 a 2400 px; no processo, o original em JPG q90 (não guarde PNG no repositório).
- Higgsfield: `generate_image_batch` (até 12 de uma vez) + `jobs_wait`; baixe pelo `result_url` com `Invoke-WebRequest`. Toda geração pelo conector gasta créditos. Confirme o enquadramento e a curadoria antes de usar.
- Tratamento de série: `filter: sepia(.2) saturate(.8) contrast(1.06) brightness(.97)` como variável `--grade` aplicada a todas as fotos.

## Mockups do Envato no Photoshop (Windows)

- Baixe pelo Claude no Chrome com a conta da Quartel já logada; descompacte em `Dropbox/CLIENTES/EMPRESAS/<Cliente>/Intentive/mockups-envato/`.
- `scripts/psd-inspecionar.jsx` lista os objetos inteligentes e o tamanho interno de cada um. Renderize a arte nesse tamanho exato.
- `scripts/psd-aplicar.jsx` abre cada objeto inteligente, cola a arte no tamanho do documento interno (não depende da resolução), salva só o interno e exporta um JPG; o PSD original nunca é salvo. Chame com `Photoshop.exe <script>` (o Photoshop da pessoa pode estar aberto: só feche documentos que o script abriu).
- Em copo e objeto cilíndrico, o que importa fica nos 60% centrais da arte: as bordas somem na curva.

## Tela de site ou app dentro de um mockup

- Gere a cena vazia com a tela em verde puro (#00FF00), o mais frontal possível. Renderize a página em código no tamanho da tela (`cdp.ps1 -scale 1.5` ou `2` para nitidez) e encaixe por homografia em CSS `matrix3d` a partir dos quatro cantos medidos na tela verde; troque a franja verde que sobra pelo preto da moldura. Script pronto: `scripts/encaixar-tela.py` (edite as cenas e os cantos medidos).
- A proporção da página renderizada precisa ser a da tela da cena (meça antes e ajuste a largura da janela).

## Logo em código

- Fonte única: os SVGs aprovados na pasta `marca/` do projeto. Todo gerador (apresentação, cartazes, telas, exportação) lê esses arquivos e troca só as cores; nenhum script guarda geometria própria do logo. Ao criar uma variação, salve-a primeiro como arquivo na `marca/` e só então use. Depois de gerar, compare o logo ampliado com o arquivo oficial.

- Use os vetores originais do cliente (`<g id>` em `<defs>`, `<use href>`), em pedaços (letras, barra, ©) quando o elemento precisa esticar.
- Exemplo de medida de logo (botão de interruptor): centro a ~0,497 × altura da barra a partir da borda direita; raio 0,29 × altura da barra. Recorte com `mask: radial-gradient(...)` para o fundo aparecer de verdade.
- Logo sobre mockup: posicione em `cqw` do container da foto e use `mix-blend-mode: multiply` para a textura do tecido/papel atravessar; reflexo de vidro com a própria foto em `screen` e baixa opacidade.
- Contorno fino: SVG com os paths inline e `vector-effect: non-scaling-stroke` em cada path (em `<use>` não funciona).
- Quina arredondada feita com traço da mesma cor (`stroke-linejoin: round`) faz parte do desenho do logo. Ao converter `fill`/`stroke` em `style`, junte tudo num atributo só: com dois `style` na mesma tag o navegador descarta o segundo, o traço some e a quina sai pontuda. Corrija trocando pela peça oficial, nunca arredondando à mão.

## Movimento

- Atrele à rolagem (um `requestAnimationFrame` por scroll, lista de jobs). Seções presas: `position: sticky` dentro de uma seção alta.
- Linhas que se desenham: `strokeDasharray = getTotalLength()`, `strokeDashoffset` pela fração rolada.
- Respeite `prefers-reduced-motion`.

## Publicar e enviar

- Artifact: republique sempre no mesmo link, enviando as imagens em `files` (`img/...`).
- Versão de envio (arquivo único para mandar a alguém): no Mac, `python3 scripts/envio.py --page <html> --w 1600 --q 72` embute JPG, PNG (até 1400 px, mantém transparência), SVG (enxugado) e as fontes do Google Fonts (só latin/latin-ext), e acrescenta o doctype que a página do artifact não tem. Abre sem internet. Teste copiando o arquivo sozinho para outra pasta e renderizando. Mire em menos de ~18 MB para caber em anexo de e-mail. Fica fora do git (`*-envio.html` no .gitignore); a entrega vai para o Dropbox do cliente. No Windows, `envio.ps1` (só JPG, fontes da internet).
- Depois de cada rodada: `git add -A; git commit; git push`.


## Figma: apresentação pelo link de protótipo

Não criar interações de clique ou seta entre as telas. Com interações, o Figma esconde o contador de páginas e, na última tela, o clique volta para a anterior (parece defeito). Sem interações, ele navega pela ordem das camadas, mostra "n / total" e para na última tela. Basta ordenar as camadas na ordem de leitura e não definir ponto de partida de fluxo.
