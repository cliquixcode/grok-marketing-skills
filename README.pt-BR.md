<p align="center">
  <img src="assets/banner.jpg" alt="Grok Marketing Skills" width="100%">
</p>

<h1 align="center">Grok Marketing Skills</h1>

<p align="center">
  <b>Direct Response • Carrossel • Hooks • Viral • Funnel</b><br>
  Skills de marketing de nível profissional para <b>Grok</b>, <b>Grok Build</b> e <b>Grok Bot</b> — em português e inglês.
</p>

<p align="center">
  <a href="https://github.com/cliquixcode/grok-marketing-skills/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/cliquixcode/grok-marketing-skills/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="skills" src="https://img.shields.io/badge/skills-9%20%C3%97%202%20idiomas-1f6feb">
  <img alt="Grok Build" src="https://img.shields.io/badge/Grok%20Build-pronto-111827">
  <img alt="Grok Bot" src="https://img.shields.io/badge/Grok%20Bot-pronto-111827">
  <a href="LICENSE"><img alt="licença" src="https://img.shields.io/badge/licen%C3%A7a-MIT-6b7280"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Português (Brasil)</b>
</p>

---

## Visão geral

Uma biblioteca de **skills**: conjuntos de instruções padronizados e testáveis que transformam o Grok em especialista para cada entrega de marketing — copy de resposta direta, funil completo, anúncios em vídeo, roteiros curtos, carrosséis, modelagem de virais e vídeos com personagem.

Cada skill define **quando usar, entradas, processo, formato de saída, regras e checklist de qualidade**, para que o resultado seja consistente e protegido contra dados inventados e alegações fora das regras.

## Instalação

### Grok Build

```bash
# macOS / Linux / WSL — skills em português, disponíveis em todos os projetos
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash
```

```powershell
# Windows PowerShell
irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1 | iex
```

Abra o `grok` em qualquer projeto e digite `/` — ex.: `/empilhamento-gancho-anuncios`, `/anti-slop-carrossel`.
Instalação só no projeto, atualização e remoção: [`docs/pt-BR/grok-build.md`](docs/pt-BR/grok-build.md).

### Grok Bot

```bash
# macOS / Linux / WSL
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target grok-bot
```

```powershell
# Windows PowerShell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Target grok-bot
```

Coloque sua `XAI_API_KEY` em `~/.grok-marketing-skills/bot/.env` e use:

```bash
grok-marketing --list
grok-marketing --skill roteiro-persuasivo-5 "Tema: marmita fit. Público: quem trabalha fora. 30s."
grok-marketing --auto "10 ganchos para anúncio de curso de inglês"
```

Uso como biblioteca (Telegram, WhatsApp, Discord, n8n): [`docs/pt-BR/grok-bot.md`](docs/pt-BR/grok-bot.md).

### Os dois de uma vez

```bash
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target all
```

> Use `--lang en` para a edição em inglês. Rodar o instalador de novo com outro idioma troca o conjunto de forma limpa.

### Grok (chat)

Cole uma `SKILL.md` na conversa e, em seguida, o seu briefing — veja [`docs/pt-BR/grok.md`](docs/pt-BR/grok.md).

## Skills

| Skill (pt-BR) | Skill (en) | O que faz | Prioridade |
|---|---|---|---|
| [`anti-slop-carrossel`](skills/pt-BR/anti-slop-carrossel/SKILL.md) | [`anti-slop-carousel`](skills/en/anti-slop-carousel/SKILL.md) | Remove "texto de IA" de carrosséis e copy curta, com nota de slop | Alta |
| [`copy-master-blaster`](skills/pt-BR/copy-master-blaster/SKILL.md) | [`copy-master-blaster`](skills/en/copy-master-blaster/SKILL.md) | Resposta direta (Caples, Halbert, Makepeace): big idea, headlines, lead, oferta | Alta |
| [`copy-senior-funil`](skills/pt-BR/copy-senior-funil/SKILL.md) | [`senior-funnel-copy`](skills/en/senior-funnel-copy/SKILL.md) | Funil completo: anúncio, PV, checkout, order bump, upsell, obrigado | Alta |
| [`empilhamento-gancho-anuncios`](skills/pt-BR/empilhamento-gancho-anuncios/SKILL.md) | [`ad-hook-stacking`](skills/en/ad-hook-stacking/SKILL.md) | Ganchos empilhados (visual + texto + fala) com matriz de testes | Alta |
| [`roteiro-persuasivo-5`](skills/pt-BR/roteiro-persuasivo-5/SKILL.md) | [`persuasive-script-5`](skills/en/persuasive-script-5/SKILL.md) | Roteiro curto em 5 etapas: Gancho → Identificação → Virada → Prova → CTA | Alta |
| [`viral-content-modeler`](skills/pt-BR/viral-content-modeler/SKILL.md) | [`viral-content-modeler`](skills/en/viral-content-modeler/SKILL.md) | Modelagem forense de virais: extrai o esqueleto e remodela sem copiar | Alta |
| [`avatar-authority-scene-engine`](skills/pt-BR/avatar-authority-scene-engine/SKILL.md) | [`avatar-authority-scene-engine`](skills/en/avatar-authority-scene-engine/SKILL.md) | Cenas de avatar de autoridade com bíblia visual e prompts consistentes | Média |
| [`saude-receita-hook-flow`](skills/pt-BR/saude-receita-hook-flow/SKILL.md) | [`health-recipe-hook-flow`](skills/en/health-recipe-hook-flow/SKILL.md) | Fluxo de cenas para vídeos de saúde e receitas, com compliance | Média |
| [`vo-luiza-video-director`](skills/pt-BR/vo-luiza-video-director/SKILL.md) | [`vo-luiza-video-director`](skills/en/vo-luiza-video-director/SKILL.md) | Direção da série Vó Luiza: bíblia, roteiro, prompts de cena | Média |

## Fluxos recomendados

| Objetivo | Sequência (pt-BR) |
|---|---|
| Carrossel do zero | `viral-content-modeler` → `anti-slop-carrossel` |
| Anúncio em vídeo | `copy-master-blaster` → `empilhamento-gancho-anuncios` |
| Funil completo | `copy-master-blaster` → `copy-senior-funil` |
| Vídeo com especialista | `roteiro-persuasivo-5` → `avatar-authority-scene-engine` |
| Episódio da Vó Luiza | `saude-receita-hook-flow` → `vo-luiza-video-director` |

## Estrutura

```
grok-marketing-skills/
├── skills/
│   ├── pt-BR/<skill>/           SKILL.md + references/ + examples/
│   └── en/<skill>/              SKILL.md + references/ + examples/
├── bot/                         Grok Bot (CLI + biblioteca, sem dependências)
├── install.sh · install.ps1     instaladores de um comando (Grok Build e Grok Bot)
├── scripts/validate_skills.py   validação + geração do catálogo
├── tests/                       testes unitários e ponta a ponta
├── templates/                   modelos de skill (pt-BR, en)
├── docs/{pt-BR,en}/             guias e arquitetura
└── catalog.json                 índice gerado das skills
```

Contrato das skills, versionamento e pipeline de qualidade: [`docs/pt-BR/arquitetura.md`](docs/pt-BR/arquitetura.md).

## Desenvolvimento

```bash
make help      # lista os comandos
make check     # validação + catálogo + testes
make catalog   # regenera o catalog.json depois de editar uma skill
```

A CI roda validação e testes em Python 3.10 e 3.13, shellcheck no instalador e o instalador do Windows de ponta a ponta.

## Contribuindo

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md). Relatos de segurança: [`SECURITY.md`](SECURITY.md).

## Licença

[MIT](LICENSE) © cliquixcode

---

<p align="center"><sub>cliquixcode • Built with Grok</sub></p>
