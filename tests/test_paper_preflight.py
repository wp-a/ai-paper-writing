from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "paper_preflight.py"


def load_preflight_module():
    spec = importlib.util.spec_from_file_location("paper_preflight", SCRIPT_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SkillArtifactTests(unittest.TestCase):
    def test_skill_frontmatter_and_reference_links_exist(self) -> None:
        content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\nname: ai-paper-writing\n"))
        lines = content.splitlines()
        self.assertLessEqual(len(lines), 45)
        for rel_link in re.findall(r"\]\(((?:references|assets)/[^)#]+)", content):
            self.assertTrue((ROOT / rel_link).is_file(), f"Missing target: {rel_link}")

    def test_bilingual_readmes_cross_link_and_embed_valid_svg_showcases(self) -> None:
        import xml.etree.ElementTree as ET

        zh = (ROOT / "README.md").read_text(encoding="utf-8")
        en = (ROOT / "README.en.md").read_text(encoding="utf-8")
        self.assertIn("[English](README.en.md)", zh)
        self.assertIn("[简体中文](README.md)", en)
        for svg_rel in (
            "docs/assets/hero-narrative-showcase.svg",
            "docs/assets/hero-narrative-showcase-en.svg",
        ):
            svg_path = ROOT / svg_rel
            self.assertTrue(svg_path.is_file(), f"Missing SVG: {svg_rel}")
            ET.parse(svg_path)

    def test_optional_gateway_and_chat_links_visible_before_demo(self) -> None:
        for filename, marker in (("README.md", "可选"), ("README.en.md", "Optional")):
            with self.subTest(filename=filename):
                readme = (ROOT / filename).read_text(encoding="utf-8")
                intro = readme.split("docs/assets/hero-", 1)[0].split("<details>", 1)[0]
                self.assertIn("](https://api.wpironman.top)", intro)
                self.assertIn("](https://chat.wpironman.top)", intro)
                self.assertIn(marker, intro)


class PaperPreflightUnitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = load_preflight_module()

    def test_section_titles_preserve_nested_math_and_macros(self) -> None:
        tex = r"\section{Bounds on $\mathcal{O}(n^{2})$ and \textbf{ Stability }}"
        self.assertEqual(
            list(self.mod.section_titles(tex)),
            [r"Bounds on $\mathcal{O}(n^{2})$ and \textbf{ Stability }"],
        )

    def test_b1_identifier_does_not_trigger_false_advisory(self) -> None:
        for kind, pattern in self.mod.CHECKS.items():
            self.assertFalse(
                kind == "possible internal label" or (
                    kind == "placeholder" and pattern.search("Table B1 compares ViT-B16.")
                )
            )

    def test_hosted_links_detect_plaintext_and_pdf_url_annotations_without_leaking_paths(self) -> None:
        text = "Page one mentions https://github.com/secret-lab/project.\fPage two is clean."
        annotations = (
            "Page  Type          URL\n"
            "   2  URI           https://huggingface.co/secret-org/model-v1\n"
        )
        links = self.mod.hosted_links(text, annotations)
        self.assertEqual(
            links,
            [
                {"page": 1, "host": "github.com"},
                {"page": 2, "host": "huggingface.co"},
            ],
        )

    def test_citation_keys_extract_multiple_commands_and_ignore_nocite_star(self) -> None:
        tex = r"As shown in \citet{vaswani2017, devlin2019} and \citep[see][]{lecun2015}.\nocite{*}"
        self.assertEqual(
            list(self.mod.citation_keys(tex)),
            ["vaswani2017", "devlin2019", "lecun2015"],
        )

    def test_cli_blocks_undefined_citation_and_todo_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            paper_dir = Path(tmp)
            (paper_dir / "main.tex").write_text(
                "\\documentclass{article}\n"
                "\\begin{document}\n"
                "\\section{Method $\\mathcal{M}$}\n"
                "TODO: tighten bound \\cite{missing2026,real2025}.\n"
                "\\bibliography{refs}\n"
                "\\end{document}\n",
                encoding="utf-8",
            )
            (paper_dir / "refs.bib").write_text(
                "@article{real2025,\n  title={A Real Paper},\n  year={2025}\n}\n",
                encoding="utf-8",
            )
            report_path = paper_dir / "preflight.json"
            completed = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_PATH),
                    "audit",
                    "--paper-dir",
                    str(paper_dir),
                    "--tex",
                    "main.tex",
                    "--max-pages",
                    "8",
                    "--output",
                    str(report_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 1)
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["verdict"]["status"], "FAIL")
            self.assertEqual(
                report["tex_audit"]["files_and_sections"]["main.tex"],
                [r"Method $\mathcal{M}$"],
            )
            self.assertEqual(report["bib_audit"]["missing_in_bib"], ["missing2026"])


if __name__ == "__main__":
    unittest.main()
