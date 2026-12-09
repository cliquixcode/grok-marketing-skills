# Arquitetura

## Princípios

1. **Uma skill, uma responsabilidade.** Cada skill resolve um tipo de entrega. Fluxos maiores encadeiam skills.
2. **Contrato padronizado.** Toda `SKILL.md` tem o mesmo frontmatter e as mesmas seções, para que pessoas, Grok Build e Grok Bot saibam onde encontrar cada coisa.
3. **Divulgação progressiva.** A `SKILL.md` tem o essencial; material extenso fica em `references/` e exemplos em `examples/`, carregados só quando necessário.
4. **Fonte única da verdade.** O `catalog.json` é gerado a partir dos frontmatters e conferido na CI. Ninguém edita à mão.
5. **Paridade bilíngue.** Toda skill existe em `pt-BR` e `en`, ligadas pelo campo `translation` e conferidas nos dois sentidos.
6. **Guarda-corpos explícitos.** Toda skill declara o que não fazer (inventar dados, alegações proibidas, credenciais falsas).

## Estrutura

```
grok-marketing-skills/
├── skills/
│   ├── pt-BR/<skill>/              SKILL.md + references/ + examples/
│   └── en/<skill>/                 SKILL.md + references/ + examples/
├── bot/grok_bot.py                 Grok Bot: CLI + biblioteca para a API do Grok
├── install.sh / install.ps1        instaladores de um comando (Grok Build, Grok Bot)
├── scripts/validate_skills.py      validação + geração do catálogo
├── tests/                          testes unitários e ponta a ponta
├── templates/                      modelos de skill (pt-BR, en)
├── docs/{en,pt-BR}/                guias
├── catalog.json                    índice gerado das skills
└── .github/                        CI, templates de issue e PR
```

## Contrato da skill

### Frontmatter

| Campo | Tipo | Regra |
|---|---|---|
| `name` | string | kebab-case, igual ao nome da pasta; vira o `/comando` no Grok Build |
| `description` | string | 1 frase, até 300 caracteres: o que faz e quando usar |
| `version` | semver | `MAJOR.MINOR.PATCH` |
| `language` | enum | `pt-BR` ou `en`, igual à pasta-mãe |
| `category` | string | ex.: `copywriting`, `conteudo`, `anuncios`, `ugc`, `video` |
| `priority` | enum | `alta/media/baixa` (pt-BR) ou `high/medium/low` (en) |
| `tags` | lista | `[a, b, c]` — também usadas no roteamento do Grok Bot |
| `compatible` | lista | `[grok, grok-bot, grok-build]` |
| `argument-hint` | string | Dica de autocompletar do comando no Grok Build |
| `translation` | string | Nome da skill equivalente no outro idioma |
| `metadata.author` | string | `cliquixcode` |
| `metadata.short-description` | string | Rótulo curto exibido no Grok Build |

### Seções obrigatórias

`Quando usar` · `Entradas` · `Processo` · `Formato de saída` · `Regras` · `Checklist de qualidade`

A seção `Referências` é obrigatória quando a skill tem arquivos de apoio; todo arquivo citado entre crases precisa existir.

## Versionamento

- **PATCH** — correção de texto, exemplo novo.
- **MINOR** — nova seção, nova referência, nova variação de saída compatível.
- **MAJOR** — mudança no formato de saída ou nas entradas obrigatórias.

Atualize os dois idiomas juntos e registre tudo no `CHANGELOG.md`.

## Pipeline de qualidade

```
editar skill → make catalog → make test → commit → CI (validação, catálogo, testes em 3.10/3.13, shellcheck, instalador Windows)
```
