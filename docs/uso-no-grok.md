# Usando as skills no Grok (chat)

Cada skill é um arquivo `SKILL.md` autocontido. Para usar no Grok (grok.com, app ou Grok no X):

## Opção 1 — Colar no início da conversa (mais rápido)

1. Abra `skills/<nome-da-skill>/SKILL.md`.
2. Copie tudo **abaixo** do bloco `---` (o frontmatter é opcional).
3. Se a skill tiver pasta `references/`, cole também os arquivos citados na seção **Referências**.
4. Na mesma mensagem, ao final, escreva o seu briefing:

```
[conteúdo da SKILL.md]

---
BRIEFING
Produto: ...
Público: ...
Objetivo: ...
```

## Opção 2 — Instruções personalizadas / Projetos

Se você usa sempre a mesma skill, cole o conteúdo da `SKILL.md` nas instruções personalizadas ou em um projeto do Grok e envie só o briefing em cada conversa.

## Opção 3 — Encadear skills

Algumas skills funcionam melhor em sequência:

| Fluxo | Sequência |
|---|---|
| Carrossel do zero | `viral-content-modeler` → `anti-slop-carrossel` |
| Vídeo de anúncio | `copy-master-blaster` (big idea) → `empilhamento-gancho-anuncios` |
| Funil completo | `copy-master-blaster` → `copy-senior-funil` |
| Vídeo com avatar | `roteiro-persuasivo-5` → `avatar-authority-scene-engine` |
| Episódio da Vó Luiza | `saude-receita-hook-flow` (receita + compliance) → `vo-luiza-video-director` |

Cole a saída da primeira skill como briefing da segunda.

## Dicas

- Quanto mais completo o quadro **Entradas** da skill, melhor o resultado.
- Peça "aplique o checklist de qualidade e corrija o que falhar" ao final da resposta.
- Para imagens e vídeos, os prompts gerados pelas skills de vídeo podem ser usados diretamente no Grok Imagine.
