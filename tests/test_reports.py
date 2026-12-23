"""Render real sample data using the packaged skill in a throwaway directory."""
from datetime import date, timedelta
import json
import base64
import xml.etree.ElementTree as ET
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = dict(
    lang="en", title="Test", headline="Just one line", role="Typesetter",
    story="The line ended in a colon.", decision="Clock out", note="For two",
    stamp="Approved", scene="An illustration", employee="Type", number="A-01",
    portrait="Headphones", intro="Meet me", shift="An original story", quirk="A tiny habit",
    farewell="A parting gift", handover="A new use", object="Ticket", gift="Two seats", ps="Afterword",
)
SAMPLES = [SAMPLE, dict(SAMPLE, lang="ja")]


class Reports(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.renderers = {}
        for edition in ("quit", "praise", "roast"):
            with zipfile.ZipFile(ROOT / "dist" / ("ai-" + edition + ".zip")) as archive:
                archive.extract("ai-" + edition + "/assets/report.html", self.folder)
                archive.extract("ai-" + edition + "/assets/pages.html", self.folder)
                self.renderers[edition] = archive.extract(
                    "ai-" + edition + "/scripts/report.py", self.folder)

    def render(self, item, path, edition="quit"):
        return subprocess.run([sys.executable, self.renderers[edition], str(path)], cwd=self.folder,
                              input=json.dumps(item, ensure_ascii=False).encode(), capture_output=True)

    def test_three_sheets_and_independent_share_image(self):
        designs = set()
        for edition in self.renderers:
            out = self.folder / (edition + ".html")
            result = self.render(dict(SAMPLE, employee="PRIVATE_ID", ps="PRIVATE_PS"), out, edition)
            self.assertEqual(result.returncode, 0, result.stderr)
            html = out.read_text(encoding="utf-8")
            designs.add(html)
            self.assertEqual(html.count('class="paper"'), 2)
            self.assertIn("break-before:page", html)
            self.assertIn("PRIVATE_ID", html)
            self.assertIn("PRIVATE_PS", html)
            encoded = re.search('base64,([^"]+)', html).group(1)
            svg = base64.b64decode(encoded).decode()
            ET.fromstring(svg)
            self.assertNotIn("PRIVATE_", svg)
            self.assertIn(SAMPLE["decision"], svg)
            self.assertNotIn("<script", html + svg)
        self.assertEqual(len(designs), 3)

    def test_avatar_is_independent_of_cover_theme(self):
        import runpy
        render = runpy.run_path(self.renderers["quit"])["render"]
        versions = [render(dict(SAMPLE, avatar=a)) for a in ("pelican", "robot", "lamp", "till")]
        self.assertEqual(len(set(versions)), 4)
        self.assertEqual(len({page.split("</article>")[0] for page in versions}), 1)

    def test_calendar_is_optional_and_local(self):
        import runpy
        calendar = runpy.run_path(self.renderers["quit"])
        suggest = calendar["candidate"]
        for iso, expected in [
            ("2026-12-18", "none"), ("2026-12-19", "christmas"),
            ("2026-12-25", "christmas"), ("2026-12-26", "none"),
            ("2026-12-28", "new-year"), ("2027-01-03", "new-year"),
            ("2027-01-04", "none"), ("2027-02-17", "none"),
            ("2036-02-01", "none")]:
            self.assertEqual(suggest(date.fromisoformat(iso)), expected)
        for iso in ("2026-02-17", "2027-02-06", "2028-01-26", "2035-02-08"):
            for days in (-8, -7, 0, 7, 8):
                point = date.fromisoformat(iso) + timedelta(days=days)
                self.assertEqual(suggest(point), "spring-festival" if abs(days) <= 7 else "none")
        render = calendar["render"]
        plain = render(SAMPLES[0])
        self.assertEqual(render(dict(SAMPLES[0], season="none")), plain)
        self.assertEqual(len({plain, *(render(dict(SAMPLES[0], season=key))
                            for key in ("christmas", "new-year", "spring-festival"))}), 4)

    def test_styles_in_each_package(self):
        import runpy
        for script in self.renderers.values():
            render = runpy.run_path(script)["render"]
            for style, effect in (("pelican", "delivery"), ("foil", "foil-glint")):
                html = render(dict(SAMPLE, style=style, season="christmas", portrait='"><script>'))
                self.assertIn("@keyframes " + effect, html)
                self.assertIn("prefers-reduced-motion", html)
                self.assertNotIn("<script", html)
                self.assertIn("&lt;script&gt;", html)
                self.assertEqual(html.count("<svg "), 4)

    def test_text_is_inert_and_output_is_exclusive(self):
        out = self.folder / "demo.html"
        item = dict(SAMPLES[0], story='<script>alert(1)</script>', scene='" onload="bad')
        self.assertEqual(self.render(item, out).returncode, 0)
        page = out.read_text(encoding="utf-8")
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script", page)
        self.assertNotIn(' onload="', page)
        self.assertNotEqual(self.render(SAMPLES[1], out).returncode, 0)
        self.assertEqual(out.read_text(encoding="utf-8"), page)

    def test_no_partial_output_for_invalid_or_extra_data(self):
        for data in [{}, dict(SAMPLE, avatar="bad"), dict(SAMPLES[0], raw_chat="unexpected"), dict(SAMPLES[0], lang="<bad>"),
                     dict(SAMPLES[0], style="untrusted"),
                     dict(SAMPLES[0], season="unknown"), dict(SAMPLES[0], profile_name="private")]:
            out = self.folder / "bad.html"
            self.assertNotEqual(self.render(data, out).returncode, 0)
            self.assertFalse(out.exists())
