# Grok Bot (API)

O `bot/grok_bot.py` carrega qualquer skill como prompt de sistema e chama a API do Grok (xAI). Roda como linha de comando (`grok-marketing`) ou como biblioteca dentro do seu bot. Só usa a biblioteca padrão do Python, sem `pip install`.

## Instalação com um comando

**macOS / Linux / WSL**

```bash
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --target grok-bot
```

**Windows PowerShell**

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Target grok-bot
```

Para instalar no Grok Build **e** no Grok Bot de uma vez: `--target all` (PowerShell: `-Target all`).

O instalador:

1. clona o repositório em `~/.grok-marketing-skills`;
2. cria `bot/.env` a partir de `bot/.env.example` (permissão `600`);
3. instala o comando `grok-marketing` em `~/.local/bin` (Windows: `~/.grok-marketing-skills/bin`).

Depois, coloque sua chave:

```bash
nano ~/.grok-marketing-skills/bot/.env    # XAI_API_KEY=...
```

| Variável | Padrão | Descrição |
|---|---|---|
| `XAI_API_KEY` | — | Chave da API criada no console da xAI (obrigatória) |
| `GROK_MODEL` | `grok-4.7` | Modelo; confira a lista atual em docs.x.ai |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | Endpoint de chat completions |
| `GROK_SKILLS_LANG` | `pt-BR` | Idioma padrão das skills (`pt-BR` ou `en`) |

## Linha de comando

```bash
grok-marketing --list
grok-marketing --skill roteiro-persuasivo-5 "Tema: marmita fit. Público: quem trabalha fora. 30s."
grok-marketing --skill anti-slop-carrossel --file meu-carrossel.txt
grok-marketing --auto "10 ganchos para anúncio de curso de inglês"
grok-marketing --skill copy-master-blaster --interactive
grok-marketing --skill copy-senior-funil --dry-run "teste"     # sem chamar a API
grok-marketing --lang en --skill ad-hook-stacking "..."         # versão em inglês
```

## Como biblioteca (Telegram, WhatsApp, Discord, n8n, backend)

```python
import sys
sys.path.insert(0, "/caminho/para/grok-marketing-skills/bot")
from grok_bot import run_skill, route

# skill explícita
texto = run_skill("empilhamento-gancho-anuncios", "Produto: curso de Excel, R$ 97. Público: CLT.")

# roteamento automático pela mensagem do usuário
skill = route(mensagem_do_usuario)
texto = run_skill(skill["name"], mensagem_do_usuario)
```

### Comandos sugeridos para bots de chat

| Comando | Skill pt-BR | Skill en |
|---|---|---|
| `/carrossel` | `anti-slop-carrossel` | `anti-slop-carousel` |
| `/copy` | `copy-master-blaster` | `copy-master-blaster` |
| `/funil` | `copy-senior-funil` | `senior-funnel-copy` |
| `/ganchos` | `empilhamento-gancho-anuncios` | `ad-hook-stacking` |
| `/roteiro` | `roteiro-persuasivo-5` | `persuasive-script-5` |
| `/viral` | `viral-content-modeler` | `viral-content-modeler` |
| `/avatar` | `avatar-authority-scene-engine` | `avatar-authority-scene-engine` |
| `/receita` | `saude-receita-hook-flow` | `health-recipe-hook-flow` |
| `/voluiza` | `vo-luiza-video-director` | `vo-luiza-video-director` |

Mensagens sem comando passam pelo `route()`. Guarde o histórico por usuário (`messages`) para permitir ajustes ("deixa o gancho 3 mais curto") e limite o tamanho do histórico para controlar custo.

## Como o prompt é montado

```
[instruções base do Grok Bot, no idioma da skill]
=== SKILL ===
[SKILL.md sem frontmatter]
=== FILE: references/... ===
[conteúdo]
```

Use `--no-references` para economizar tokens quando os arquivos de apoio não forem necessários.

## Segurança

- `bot/.env` está no `.gitignore`; nunca faça commit dele.
- Em produção, guarde a chave em um gerenciador de segredos e injete como variável de ambiente.
