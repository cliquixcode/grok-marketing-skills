"""Tests for the Grok Bot library (no network calls)."""
from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bot"))

import grok_bot  # noqa: E402


class RoutingTest(unittest.TestCase):
    CASES = {
        "pt-BR": {
            "roteiro de 30 segundos para reels": "roteiro-persuasivo-5",
            "revisar meu carrossel do instagram": "anti-slop-carrossel",
            "tirar cara de IA do texto": "anti-slop-carrossel",
            "10 ganchos para anúncio": "empilhamento-gancho-anuncios",
            "página de vendas e checkout com order bump": "copy-senior-funil",
            "roteiro ugc de unboxing para o criador": "roteiros-ugc",
            "briefing para criador ugc com direitos de uso": "briefing-criador-ugc",
            "sequência de carrinho abandonado no whatsapp": "sequencias-email-whatsapp",
            "emails de boas-vindas": "sequencias-email-whatsapp",
            "analisar post viral": "viral-content-modeler",
            "headline carta de vendas resposta direta": "copy-master-blaster",
        },
        "en": {
            "30 second reels script": "persuasive-script-5",
            "edit my instagram carousel": "anti-slop-carousel",
            "make this ai text sound human": "anti-slop-carousel",
            "10 hooks for a video ad": "ad-hook-stacking",
            "sales page and checkout with order bump": "senior-funnel-copy",
            "ugc testimonial script for a creator": "ugc-ad-scripts",
            "creator brief with usage rights and deliverables": "ugc-creator-brief",
            "abandoned cart whatsapp sequence": "email-whatsapp-sequences",
            "welcome email sequence": "email-whatsapp-sequences",
            "reverse engineer this viral post": "viral-content-modeler",
            "direct response sales letter headline": "copy-master-blaster",
        },
    }

    def test_routes_to_expected_skill(self):
        for lang, cases in self.CASES.items():
            for brief, expected in cases.items():
                with self.subTest(lang=lang, brief=brief):
                    self.assertEqual(grok_bot.route(brief, lang)["name"], expected)


class SkillLookupTest(unittest.TestCase):
    def test_shared_name_respects_language(self):
        self.assertEqual(grok_bot.get_skill("copy-master-blaster", "en")["language"], "en")
        self.assertEqual(grok_bot.get_skill("copy-master-blaster", "pt-BR")["language"], "pt-BR")

    def test_unknown_skill_raises(self):
        with self.assertRaises(grok_bot.SkillNotFound):
            grok_bot.get_skill("does-not-exist")

    def test_system_prompt_contains_skill_and_references(self):
        skill = grok_bot.get_skill("anti-slop-carousel", "en")
        prompt = grok_bot.build_system_prompt(skill)
        self.assertIn("# Anti-Slop Carousel", prompt)
        self.assertIn("=== FILE: references/slop-patterns.md ===", prompt)
        self.assertNotIn("\nname: anti-slop-carousel", prompt)


class ApiTest(unittest.TestCase):
    def test_chat_requires_api_key(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                grok_bot.chat([{"role": "user", "content": "hi"}])

    def test_cli_dry_run(self):
        self.assertEqual(grok_bot.main(["--lang", "en", "--auto", "--dry-run", "10 hooks for an ad"]), 0)


if __name__ == "__main__":
    unittest.main()
