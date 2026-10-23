---
description: Abre um projeto novo de cliente na área de trabalho do Intentive
argument-hint: <nome do cliente>
---

Abra um projeto novo do Intentive para o cliente: $ARGUMENTS

Use a skill `intentive`. Fale em português do Brasil, sem travessão.

1. Confirme que a pasta aberta é uma área de trabalho (tem `CLAUDE.md`, `PASSAGEM.md` e `projetos/_modelo/`). Se não for, sugira `/intentive:configurar` e pare.
2. Se o nome do cliente não veio, pergunte. Crie `projetos/<nome-em-minusculas-sem-espacos>/` copiando `projetos/_modelo/`. Se a pasta já existir, não sobrescreva: abra o projeto existente.
3. Pergunte, numa mensagem só: a entrada (0 marca + identidade, 1 nova identidade, 2 apresentação, 3 Figma, ou desdobramento), quem é a **Direção** do projeto e se há briefing ou material para anexar.
4. Preencha a ficha (`README.md` do projeto), guarde o briefing em `briefing/` e procure a pasta do cliente no Dropbox da Quartel (`CLIENTES/EMPRESAS/<CLIENTE>/`). Se achar, leia o manual de marca e algumas artes aplicadas e resuma o que aprendeu na ficha e no `brand-dna.md`.
5. Acrescente a linha do projeto na tabela de `projetos/README.md`, atualize `PASSAGEM.md` e faça commit local.
6. Proponha o primeiro passo da entrada escolhida.
