# Arquitetura do repositório

## Princípios

1. **Uma skill, uma responsabilidade.** Cada skill resolve um tipo de entrega. Fluxos maiores encadeiam skills.
2. **Contrato padronizado.** Toda `SKILL.md` tem o mesmo frontmatter e as mesmas seções, para que pessoas e o Grok Bot saibam onde encontrar cada coisa.
3. **Divulgação progressiva.** A `SKILL.md` contém o essencial; detalhes extensos ficam em `references/` e exemplos em `examples/`, carregados só quando necessário.
4. **Fonte única da verdade.** O `catalog.json` é gerado a partir dos frontmatters e validado na CI; ninguém edita à mão.
5. **Guarda-corpos explícitos.** Toda skill declara o que não fazer (inventar dados, alegações proibidas, credenciais falsas).

## Estrutura

```
grok-marketing-skills/
├── README.md
├── catalog.json                  # gerado: índice das skills
├── assets/banner.jpg
├── skills/
│   └── <nome-da-skill>/
│       ├── SKILL.md              # contrato da skill (obrigatório)
│       ├── references/           # material de apoio (opcional)
│       └── examples/             # exemplos de entrada/saída (opcional)
├── bot/
│   ├── grok_bot.py               # CLI + biblioteca para a API do Grok
│   └── .env.example
├── templates/SKILL_TEMPLATE.md   # ponto de partida para novas skills
├── scripts/validate_skills.py    # validação + geração do catálogo
├── docs/                         # guias de uso e padrões
└── .github/                      # CI, templates de issue e PR
```

## Contrato da skill

### Frontmatter

| Campo | Tipo | Regra |
|---|---|---|
| `name` | string | kebab-case, igual ao nome da pasta |
| `description` | string | 1 frase, até 300 caracteres: o que faz e quando usar |
| `version` | semver | `MAJOR.MINOR.PATCH` |
| `language` | string | `pt-BR` |
| `category` | string | `copywriting`, `conteudo`, `anuncios`, `video` |
| `priority` | enum | `alta`, `media`, `baixa` |
| `tags` | lista | `[a, b, c]` |
| `compatible` | lista | `[grok, grok-bot]` |

### Seções obrigatórias

`Quando usar` · `Entradas` · `Processo` · `Formato de saída` · `Regras` · `Checklist de qualidade`

A seção `Referências` é obrigatória quando a skill tem arquivos de apoio; todo arquivo citado entre crases precisa existir (a validação confere).

## Versionamento

- **PATCH**: correção de texto, exemplo novo.
- **MINOR**: nova seção, nova referência, nova variação de saída compatível.
- **MAJOR**: mudança no formato de saída ou nas entradas obrigatórias.

Registre toda mudança no `CHANGELOG.md`.

## Pipeline de qualidade

```
editar skill → python scripts/validate_skills.py --catalog → commit → CI valida estrutura e catálogo
```
