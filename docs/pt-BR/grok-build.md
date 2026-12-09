# Instalando no Grok Build

O [Grok Build](https://x.ai/cli) é o agente de código e CLI da xAI. Ele carrega skills de pastas com `SKILL.md` e transforma cada uma em um comando (`/<nome-da-skill>`). Todas as skills deste repositório já seguem esse formato.

## Requisitos

- Grok Build instalado (`grok` no PATH):
  ```bash
  curl -fsSL https://x.ai/cli/install.sh | bash        # macOS / Linux / WSL
  irm https://x.ai/cli/install.ps1 | iex               # Windows PowerShell
  ```
- `git`

## Instalação com um comando

**macOS / Linux / WSL**

```bash
# skills em português (padrão), disponíveis em todos os projetos
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash

# skills em inglês
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang en
```

**Windows PowerShell**

```powershell
irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1 | iex

# skills em inglês
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.ps1))) -Lang en
```

## Onde as skills ficam

| Escopo | Flag | Pasta | Disponível em |
|---|---|---|---|
| Usuário (padrão) | `--scope user` | `~/.grok/skills/` | Todos os projetos |
| Projeto | `--scope project` | `./.grok/skills/` | Só no repositório atual |

```bash
# escopo de projeto, rode na raiz do seu projeto
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --scope project
```

Faça commit de `./.grok/skills/` se quiser que todo o time receba as skills.

## Usando as skills

```bash
cd seu-projeto
grok
```

Digite `/` para listar as skills ou chame uma diretamente:

```
/empilhamento-gancho-anuncios Produto: curso de Excel, R$ 97. Público: CLT. Formato: UGC, 30s.
/anti-slop-carrossel <cole seu carrossel>
/copy-senior-funil Oferta: ... Funil: anúncio → PV → checkout → bump → upsell
```

O Grok Build também pode escolher a skill sozinho quando o pedido combina com a descrição dela.

## Atualizar, trocar de idioma, desinstalar

```bash
# atualizar (rode o instalador de novo)
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash

# trocar de idioma: instala o novo conjunto e remove o anterior
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --lang en

# desinstalar
curl -fsSL https://raw.githubusercontent.com/cliquixcode/grok-marketing-skills/main/install.sh | bash -s -- --uninstall
```

O instalador registra o que instalou em `.grok-marketing-skills.manifest` e só mexe nessas pastas; suas outras skills ficam intactas.

## Instalação manual

```bash
git clone https://github.com/cliquixcode/grok-marketing-skills.git
mkdir -p ~/.grok/skills
cp -R grok-marketing-skills/skills/pt-BR/* ~/.grok/skills/    # ou skills/en/*
```

Opção para desenvolvimento: link simbólico em vez de cópia, para que `git pull` atualize as skills:

```bash
./install.sh --target grok-build --link
```

## Problemas comuns

| Sintoma | Solução |
|---|---|
| A skill não aparece no `/` | Reinicie o `grok`; confira se `~/.grok/skills/<nome>/SKILL.md` existe |
| Aviso "already exists" | Já existe uma pasta com o mesmo nome que não foi instalada por esta ferramenta. Renomeie ou remova e rode de novo |
| Skills de projeto não aparecem | Rode `grok` dentro do repositório que contém `.grok/skills/` |
