# Contribuindo

## Criar uma skill nova

1. Copie o template:
   ```bash
   mkdir -p skills/minha-skill
   cp templates/SKILL_TEMPLATE.md skills/minha-skill/SKILL.md
   ```
2. Preencha frontmatter e todas as seções obrigatórias (ver `docs/arquitetura.md`).
3. Coloque material extenso em `references/` e exemplos em `examples/`, citando-os na seção **Referências**.
4. Valide e regenere o catálogo:
   ```bash
   python scripts/validate_skills.py --catalog
   ```
5. Teste no Grok (colando a skill) ou no Grok Bot:
   ```bash
   python bot/grok_bot.py --skill minha-skill "briefing de teste"
   ```
6. Atualize `CHANGELOG.md` e a tabela do `README.md`.

## Alterar uma skill existente

- Suba a `version` no frontmatter conforme a regra de versionamento.
- Rode a validação com `--catalog` antes do commit.

## Padrões de escrita

- Português do Brasil, instruções no imperativo, frases curtas.
- Toda skill tem guarda-corpos: não inventar dados, depoimentos, estudos ou credenciais.
- Exemplos com dados fictícios devem deixar isso claro ou usar placeholders.

## Commits

Mensagens no formato `tipo(escopo): descrição`, por exemplo:

- `feat(viral-content-modeler): adiciona ficha para threads no X`
- `fix(copy-senior-funil): corrige ordem dos blocos da PV curta`
- `docs: atualiza guia do Grok Bot`
