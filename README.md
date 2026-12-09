<p align="center">
  <img src="assets/banner.jpg" alt="Grok Marketing Skills" width="100%">
</p>

<h1 align="center">Grok Marketing Skills</h1>

<p align="center">
  <b>Direct Response • Carrossel • Hooks • Viral • Funnel</b><br>
  Skills de marketing em PT-BR para usar no <b>Grok</b> e no <b>Grok Bot</b>.<br>
  <sub>cliquixcode • Built with Grok</sub>
</p>

<p align="center">
  <img alt="skills" src="https://img.shields.io/badge/skills-9-1f6feb">
  <img alt="idioma" src="https://img.shields.io/badge/idioma-pt--BR-0b7285">
  <img alt="compatível" src="https://img.shields.io/badge/compat%C3%ADvel-Grok%20%7C%20Grok%20Bot-111827">
  <img alt="licença" src="https://img.shields.io/badge/licen%C3%A7a-MIT-6b7280">
</p>

---

## O que é

Uma biblioteca de **skills**: instruções profissionais, padronizadas e testáveis que transformam o Grok em um especialista de marketing para cada tipo de entrega: copy de resposta direta, funil, anúncios, roteiros, carrosséis, conteúdo viral e vídeos com personagem.

Cada skill define **quando usar, entradas, processo, formato de saída, regras e checklist de qualidade**. Assim o resultado sai consistente, com guarda-corpos contra dados inventados e alegações proibidas.

## Skills

### Alta prioridade

| Skill | O que faz |
|---|---|
| [`anti-slop-carrossel`](skills/anti-slop-carrossel/SKILL.md) | Remove "texto de IA" de carrosséis e copy PT-BR, com diagnóstico e nota de slop |
| [`copy-master-blaster`](skills/copy-master-blaster/SKILL.md) | Copy de resposta direta (Caples, Halbert, Makepeace): big idea, headlines, lead, bullets, oferta |
| [`copy-senior-funil`](skills/copy-senior-funil/SKILL.md) | Funil completo: anúncio, página de vendas, checkout, order bump, upsell, obrigado |
| [`empilhamento-gancho-anuncios`](skills/empilhamento-gancho-anuncios/SKILL.md) | Ganchos empilhados (visual + texto + fala) com matriz de testes para hook rate |
| [`roteiro-persuasivo-5`](skills/roteiro-persuasivo-5/SKILL.md) | Roteiro curto em 5 etapas: Gancho → Identificação → Virada → Prova → CTA |
| [`viral-content-modeler`](skills/viral-content-modeler/SKILL.md) | Modelagem forense de posts virais: extrai o esqueleto e remodela sem copiar |

### Média prioridade

| Skill | O que faz |
|---|---|
| [`avatar-authority-scene-engine`](skills/avatar-authority-scene-engine/SKILL.md) | Cenas de avatar de autoridade com bíblia visual e prompts consistentes |
| [`saude-receita-hook-flow`](skills/saude-receita-hook-flow/SKILL.md) | Fluxo de cenas para vídeos de saúde e receitas, com compliance |
| [`vo-luiza-video-director`](skills/vo-luiza-video-director/SKILL.md) | Direção da série da Vó Luiza: bíblia da personagem, roteiro e prompts de cena |

## Início rápido

### No Grok (chat)

1. Abra a `SKILL.md` da skill desejada.
2. Cole o conteúdo no Grok e, no final, o seu briefing.
3. Peça para aplicar o checklist de qualidade.

Guia completo: [`docs/uso-no-grok.md`](docs/uso-no-grok.md)

### No Grok Bot (API)

```bash
git clone https://github.com/cliquixcode/grok-marketing-skills.git
cd grok-marketing-skills
cp bot/.env.example bot/.env   # preencha XAI_API_KEY

python bot/grok_bot.py --list
python bot/grok_bot.py --skill roteiro-persuasivo-5 "Tema: marmita fit. Público: quem trabalha fora. 30s."
python bot/grok_bot.py --auto "10 ganchos para anúncio de curso de inglês"
python bot/grok_bot.py --skill copy-master-blaster --interactive
```

Também funciona como biblioteca dentro do seu bot de Telegram, WhatsApp, Discord ou n8n:

```python
from grok_bot import run_skill, route
resposta = run_skill("anti-slop-carrossel", texto_do_usuario)
```

Guia completo: [`docs/uso-no-grok-bot.md`](docs/uso-no-grok-bot.md)

## Fluxos recomendados

| Objetivo | Sequência de skills |
|---|---|
| Carrossel do zero | `viral-content-modeler` → `anti-slop-carrossel` |
| Anúncio em vídeo | `copy-master-blaster` → `empilhamento-gancho-anuncios` |
| Funil completo | `copy-master-blaster` → `copy-senior-funil` |
| Vídeo com especialista | `roteiro-persuasivo-5` → `avatar-authority-scene-engine` |
| Episódio da Vó Luiza | `saude-receita-hook-flow` → `vo-luiza-video-director` |

## Estrutura

```
grok-marketing-skills/
├── skills/<nome>/          SKILL.md + references/ + examples/
├── bot/                    Grok Bot (CLI + biblioteca)
├── templates/              modelo para novas skills
├── scripts/                validação e geração do catálogo
├── docs/                   guias e arquitetura
├── catalog.json            índice gerado das skills
└── assets/banner.jpg
```

Detalhes do contrato das skills e do versionamento: [`docs/arquitetura.md`](docs/arquitetura.md)

## Qualidade

```bash
python scripts/validate_skills.py --catalog
```

Valida frontmatter, seções obrigatórias e arquivos referenciados, e regenera o `catalog.json`. A mesma checagem roda automaticamente a cada push.

## Contribuindo

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md) e use [`templates/SKILL_TEMPLATE.md`](templates/SKILL_TEMPLATE.md) como ponto de partida.

## Licença

[MIT](LICENSE) © cliquixcode

---

<p align="center"><sub>cliquixcode • Built with Grok</sub></p>
