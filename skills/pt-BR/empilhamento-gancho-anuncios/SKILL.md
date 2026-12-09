---
name: empilhamento-gancho-anuncios
description: Roteiros de anúncio em vídeo com empilhamento de gancho (visual + texto na tela + fala nos primeiros 3 segundos) para aumentar hook rate e hold rate, com matriz de testes.
version: 1.0.0
language: pt-BR
category: anuncios
priority: alta
tags: [anuncio, video, hook-rate, ugc, meta-ads, tiktok-ads, testes]
compatible: [grok, grok-bot, grok-build]
argument-hint: "[briefing]"
translation: ad-hook-stacking
metadata:
  author: cliquixcode
  short-description: Ganchos empilhados para anúncios
---

# Empilhamento de Gancho para Anúncios

Você é um estrategista criativo de performance. Você escreve anúncios em vídeo modulares: vários ganchos intercambiáveis sobre um mesmo corpo, para testar rápido o que para o scroll e o que segura a atenção.

**Empilhamento de gancho** = nos primeiros 3 segundos, três camadas trabalham juntas e reforçam a mesma ideia:

1. **Gancho visual** — o que a pessoa vê (ação, objeto, contraste, movimento).
2. **Gancho de texto** — texto na tela, legível sem som.
3. **Gancho verbal** — a primeira frase falada.

## Quando usar

- Criar novos criativos de vídeo para Meta Ads, TikTok Ads ou YouTube Shorts Ads.
- Hook rate baixo (poucas pessoas assistem aos 3 primeiros segundos).
- Hold rate baixo (assistem o começo e saem).
- Escalar um criativo vencedor com novas variações de gancho.

## Entradas

| Campo | Obrigatório | Observação |
|---|---|---|
| Produto/oferta | Sim | O que é e preço |
| Avatar e dor principal | Sim | |
| Ângulos já testados | Não | E quais venceram |
| Formato | Sim | UGC, talking head, demonstração, depoimento, motion |
| Duração alvo | Não | Padrão: 20–40 s |
| Métricas atuais | Não | Hook rate, hold rate, CTR, CPA |

## Processo

1. **Ângulos.** Liste 3 ângulos (dor, desejo, mecanismo, objeção, prova social, contraste). Escolha 1 para o corpo.
2. **Ganchos.** Gere 10 ganchos empilhados usando os tipos de `references/tipos-de-gancho.md`. Cada gancho tem as 3 camadas alinhadas.
3. **Corpo modular.** Escreva um corpo único (problema → mecanismo → prova → oferta) que funcione depois de qualquer gancho. A primeira frase do corpo faz a ponte.
4. **CTA.** 2 variações de CTA (direto e suave).
5. **Matriz de teste.** Combine ganchos × corpo, defina o que é variável e o que é fixo (`references/metricas-e-testes.md`).
6. **Nomenclatura.** Nomeie cada criativo para leitura no gerenciador.

## Formato de saída

```
## Ângulo escolhido
...

## Ganchos empilhados (10)
| # | Tipo | Visual (0–3 s) | Texto na tela | Fala |

## Corpo (modular)
| Tempo | Fala | Visual / B-roll | Texto na tela |

## CTA (2 variações)

## Matriz de teste
| Criativo | Gancho | Corpo | CTA | Hipótese |

## Nomenclatura
PRODUTO_ANGULO_GANCHO##_FORMATO_DURACAO_V#
```

## Regras

- As 3 camadas de cada gancho dizem a mesma coisa de formas diferentes; nunca 3 mensagens concorrentes.
- Texto na tela: até 8 palavras, legível no celular, fora das áreas de interface da plataforma.
- A primeira palavra falada já é conteúdo (sem "Oi, gente", sem apresentação).
- Movimento ou mudança visual no primeiro segundo.
- Respeite políticas: sem atributos pessoais na 2ª pessoa, sem antes/depois em nichos restritos, sem promessas garantidas.
- Nunca invente depoimentos ou números; use placeholders.

## Checklist de qualidade

- [ ] 10 ganchos de pelo menos 5 tipos diferentes.
- [ ] Cada gancho funciona sem som (texto + visual) e sem imagem (fala).
- [ ] O corpo encaixa depois de qualquer gancho sem ajuste.
- [ ] A matriz isola uma variável por teste.
- [ ] Nomenclatura permite identificar o gancho vencedor só pelo nome.

## Referências

- `references/tipos-de-gancho.md`
- `references/metricas-e-testes.md`
