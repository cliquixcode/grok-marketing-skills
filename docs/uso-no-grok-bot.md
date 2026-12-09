# Usando as skills no Grok Bot (API)

O repositório inclui um bot pronto em `bot/grok_bot.py` que carrega qualquer skill como prompt de sistema e chama a API do Grok (xAI). Ele roda como linha de comando ou como biblioteca dentro do seu próprio bot.

## Requisitos

- Python 3.9+
- Uma chave de API do Grok, criada no console da xAI (console.x.ai)
- Nenhuma dependência externa

## Configuração

```bash
cp bot/.env.example bot/.env
# edite bot/.env e preencha XAI_API_KEY
```

| Variável | Padrão | Descrição |
|---|---|---|
| `XAI_API_KEY` | — | Chave da API (obrigatória) |
| `GROK_MODEL` | `grok-4.7` | Modelo; confira os disponíveis em docs.x.ai |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | Endpoint compatível com chat completions |

## Linha de comando

```bash
# listar skills
python bot/grok_bot.py --list

# rodar uma skill com briefing inline
python bot/grok_bot.py --skill roteiro-persuasivo-5 "Tema: marmita fit. Público: quem trabalha fora. 30s."

# briefing em arquivo
python bot/grok_bot.py --skill anti-slop-carrossel --file meu-carrossel.txt

# deixar o bot escolher a skill
python bot/grok_bot.py --auto "preciso de 10 ganchos para anúncio de curso de inglês"

# conversa contínua com a skill carregada
python bot/grok_bot.py --skill copy-master-blaster --interactive

# conferir a montagem sem gastar créditos
python bot/grok_bot.py --skill copy-senior-funil --dry-run "teste"
```

## Como biblioteca (Telegram, WhatsApp, Discord, n8n, backend)

```python
import sys
sys.path.insert(0, "caminho/para/grok-marketing-skills/bot")
from grok_bot import run_skill, route

# skill explícita
texto = run_skill("empilhamento-gancho-anuncios", "Produto: curso de Excel, R$ 97. Público: CLT.")

# roteamento automático a partir da mensagem do usuário
skill = route(mensagem_do_usuario)
texto = run_skill(skill["name"], mensagem_do_usuario)
```

### Padrão recomendado para bots de chat

1. Comando por skill: `/carrossel`, `/copy`, `/funil`, `/ganchos`, `/roteiro`, `/viral`, `/avatar`, `/receita`, `/voluiza`.
2. Mensagem sem comando → `route()` escolhe a skill.
3. Guarde o histórico por usuário (lista de `messages`) para permitir ajustes ("deixa o gancho 3 mais curto").
4. Limite o tamanho do histórico para controlar custo.

| Comando sugerido | Skill |
|---|---|
| `/carrossel` | `anti-slop-carrossel` |
| `/copy` | `copy-master-blaster` |
| `/funil` | `copy-senior-funil` |
| `/ganchos` | `empilhamento-gancho-anuncios` |
| `/roteiro` | `roteiro-persuasivo-5` |
| `/viral` | `viral-content-modeler` |
| `/avatar` | `avatar-authority-scene-engine` |
| `/receita` | `saude-receita-hook-flow` |
| `/voluiza` | `vo-luiza-video-director` |

## Como o prompt é montado

```
[instruções base do Grok Bot]
=== SKILL ===
[SKILL.md sem frontmatter]
=== ARQUIVO DE APOIO: references/... ===
[conteúdo]
```

Use `--no-references` para economizar tokens quando os arquivos de apoio não forem necessários.

## Segurança

- Nunca versione `bot/.env` (já está no `.gitignore`).
- Em produção, guarde a chave em um gerenciador de segredos.
