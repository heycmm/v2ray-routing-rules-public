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
            output = subprocess.check_output(
                [sys.executable, str(ROOT / "export_mihomo.py"), *profile], text=True)
            rules = [line[4:].split(",") for line in output.splitlines()[1:]]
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


if __name__ == "__main__":
    unittest.main()
