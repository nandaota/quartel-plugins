# Plugins da Quartel Design

## Intentive

A ferramenta de direção criativa da Quartel: do briefing à apresentação de marca refinada, com o crítico e os critérios que a Quartel usa para aprovar uma peça.

### Instalar (uma vez por computador)

Você precisa do app do Claude (aba **Code**) ou do Claude Code no terminal.

No terminal:

```bash
claude plugin marketplace add https://github.com/nandaota/quartel-plugins.git
```

```bash
claude plugin install intentive@quartel
```

Ou, dentro de uma sessão do Claude Code, digite `/plugin marketplace add https://github.com/nandaota/quartel-plugins.git` e depois `/plugin install intentive@quartel`.

Depois abra uma sessão em qualquer pasta e rode `/intentive:configurar`. O Claude pergunta o seu nome, cria a sua área de trabalho em `Documentos/Claude Projetos/Intentive` e confere o que falta neste computador (navegador para captura, Python, conectores de imagem, Dropbox).

### Usar

- Abra a sua área de trabalho no Claude Code.
- `/intentive:novo-projeto <cliente>` abre um projeto novo.
- No resto, peça normalmente ("monte a apresentação", "rodada de cartazes", "refine a faixa de paleta"). A skill entra sozinha.

### Atualizar

Quando sair uma versão nova:

```bash
claude plugin marketplace update quartel
```

```bash
claude plugin update intentive@quartel
```

### Como funciona

- O plugin é só leitura: traz o método, os critérios e os scripts. Ninguém envia nada para este repositório.
- Os seus projetos ficam na sua área de trabalho, no seu computador (e, se quiser, num repositório privado seu). Material de cliente nunca vem para cá.
- Ideias para melhorar o Intentive vão para `sugestoes-intentive.md` na sua área de trabalho. Leve ao Fernando.
