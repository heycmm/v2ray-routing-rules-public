"""Regression checks on the actual exported order; no network or GeoIP lookup."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROXY = "🔰 节点选择"
STEAM = "📲 Steam"
BLOCK = "🛑 全球拦截"


def first_domain_rule(rules, host):
    # Domain-only requests: skip process, address and location rules.
    for kind, value, *args in rules:
        if kind == "MATCH":
            return kind, value
        if ((kind == "DOMAIN" and host == value) or
                (kind == "DOMAIN-SUFFIX" and (host == value or host.endswith("." + value))) or
                (kind == "DOMAIN-KEYWORD" and value in host)):
            return kind, args[0]
    raise AssertionError("missing fallback")


def exported_rules(profile: list[str]) -> list[list[str]]:
    output = subprocess.check_output(
        [sys.executable, str(ROOT / "export_mihomo.py"), *profile], text=True)
    return [line[4:].split(",") for line in output.splitlines()[1:]]


class MetaRoutes(unittest.TestCase):
    def test_exports(self):
        hosts = """
            auth.meta.com accountscenter.meta.com ai.meta.com astryx.atmeta.com
            facebook.com graph.facebook.com connect.facebook.net facebookconnect.com
            scontent.fbcdn.net fbcdn.com lookaside.fbsbx.com fbsbx.net tfbnw.net
            facebook-hardware.com fb.gg fbcdn-a.akamaihd.net
            i.instagram.com graph.instagram.com cdninstagram.com ig.me igcdn.com igtv.com
            messenger.com m.me fbmessenger.com www.threads.com threads.net
            web.whatsapp.com static.whatsapp.net wa.me meta.ai muse.ai
            llama.com metaaiusercontent.com metaaivm.com vibes.ai
            oculus.com oculuscdn.com ocul.us oculusvr.com oculusforbusiness.com
        """.split()
        for profile in ([], ["--playstation"]):
            rules = exported_rules(profile)
            for host in hosts:
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(first_domain_rule(rules, host)[1], PROXY)
            for host, expected in {
                "staticxx.facebook.com": BLOCK, "steamcdn-a.akamaihd.net": STEAM,
                "whatsapp-brand.example": STEAM,
            }.items():
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(first_domain_rule(rules, host)[1], expected)
            for host in ("meta.com.example", "notmeta.com", "other.akamaihd.net",
                         "nested.fbcdn-a.akamaihd.net"):
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(first_domain_rule(rules, host)[0], "MATCH")


class GitHubAndRemoteRoutes(unittest.TestCase):
    def test_service_precedence(self) -> None:
        selected = """
            api.github.com raw.githubusercontent.com release-assets.githubusercontent.com
            codespace.github.dev api.githubcopilot.com api.business.githubcopilot.com
            default.exp-tas.com production-copilot-host-eastasia.webpubsub.azure.com
            fulcio.githubapp.com www.githubstatus.com ghcr.io
            docker.pkg.github.com docker-proxy.pkg.github.com
            npmregistryv2prod.blob.core.windows.net productionresultssa199.blob.core.windows.net
            auth.cloud.google clientaicode.googleapis.com ssl.gstatic.com fonts.googleapis.com
            remotedesktop.google.com remotedesktop-pa.googleapis.com instantmessaging-pa.googleapis.com
            instantmessaging-pa.clients6.google.com stun.l.google.com stun4.l.google.com
        """.split()
        expected = {host: PROXY for host in selected}
        expected.update({
            "collector.githubapp.com": BLOCK, "sub.collector.githubapp.com": BLOCK,
            "csi.gstatic.com": BLOCK, "baidut.github.io": BLOCK,
            "other.gstatic.com": STEAM, "docker.com": STEAM,
            "other.webpubsub.azure.com": "Ⓜ️ 微软服务",
            "other.blob.core.windows.net": "Ⓜ️ 微软服务",
            "sub.productionresultssa1.blob.core.windows.net": "Ⓜ️ 微软服务",
        })
        for profile in ([], ["--playstation"]):
            rules = exported_rules(profile)
            for host, policy in expected.items():
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(first_domain_rule(rules, host)[1], policy)
            for host in ("notgithub.dev", "githubcopilot.com.example", "other.exp-tas.com",
                         "other.run.app"):
                with self.subTest(profile=profile, host=host):
                    self.assertEqual(first_domain_rule(rules, host)[0], "MATCH")


if __name__ == "__main__":
    unittest.main()
