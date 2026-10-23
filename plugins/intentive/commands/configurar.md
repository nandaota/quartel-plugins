---
description: Prepara o Intentive neste computador e cria a área de trabalho da pessoa
---

Prepare o Intentive para quem está usando, neste computador. Fale em português do Brasil, sem travessão, e faça você mesmo tudo o que for burocrático; a pessoa só responde.

1. **Quem é.** Pergunte o nome da pessoa (sugira o de `git config user.name`, se houver).
2. **Onde fica a área de trabalho.** Proponha `Documentos/Claude Projetos/Intentive` (no Windows, `%USERPROFILE%\Documents\Claude Projetos\Intentive`; no Mac, `~/Documents/Claude Projetos/Intentive`). Se a pasta já existir e tiver `CLAUDE.md`, `PASSAGEM.md` e `projetos/`, ela já é uma área de trabalho: não sobrescreva nada, só confira o campo **Pessoa**.
3. **Crie a área** copiando `${CLAUDE_PLUGIN_ROOT}/skills/intentive/modelo-area/` (inclusive `.gitignore`) para a pasta escolhida. Preencha **Pessoa** no `CLAUDE.md`.
4. **Git local.** Rode `git init` na área e faça o primeiro commit. Pergunte se a pessoa quer guardar a área num repositório próprio no GitHub dela (privado). Se quiser, anote o endereço em **Remoto git** e configure o `origin`. Nunca use o repositório do plugin nem o de outra pessoa como remoto.
5. **Dropbox.** Procure a pasta da Quartel no Dropbox (`CLIENTES/EMPRESAS/`). Se achar, anote o caminho no `CLAUDE.md`; se não, diga que os projetos funcionam sem ela e que o caminho pode entrar depois.
6. **Ferramentas de captura.** Confira o que os scripts de `${CLAUDE_PLUGIN_ROOT}/skills/intentive/scripts/` precisam: no Windows, Edge e PowerShell (`cdp.ps1`, `jpg.ps1`); no Mac, Chrome e Python 3 (`cdp.py`, `jpg.sh`, `envio.py`). Diga o que falta e como instalar.
7. **Geradores de imagem.** Veja se o conector do Higgsfield (e, se houver, Magnific e Artlist) aparece nesta sessão. Se não, explique que cada pessoa conecta a conta da Quartel nas configurações de conectores do app do Claude.
8. **Feche** com um resumo de três ou quatro linhas: onde ficou a área, o que já funciona, o que falta, e como começar (`/intentive:novo-projeto` ou "novo projeto: <nome>", com a área aberta no Claude Code).
