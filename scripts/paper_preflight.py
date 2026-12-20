#!/usr/bin/env python3
"""Mechanical checks for an existing LaTeX build. Never compiles or executes TeX.

Uses Python 3.9+ and Poppler. Static scans cover literal inputs and common
citation commands, not arbitrary TeX expansion. PASS is not editorial approval.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

# Match left-to-right: a comment can contain \verb and vice versa.
NON_PROSE = re.compile(
    r"\\begin\{(verbatim\*?|lstlisting|minted|comment)\}.*?\\end\{\1\}"
    r"|\\verb\*?([^\w\s])[^\n]*?\2"
    r"|(?P<escaped>\\[\\%])|%[^\n]*", re.S
)
OPTIONS = r"(?:\s*\[[^\]]*\])*\s*"
INPUT = re.compile(r'\\(?:input|include|subfile)\b\s*(?:\{([^{}]*)\}|"([^"]+)"|([^\s%{}\\]+))')
RESOURCE = re.compile(r"\\(?:bibliography|addbibresource)\b" + OPTIONS + r"\{([^{}]*)\}")
KEY_GROUP = re.compile(OPTIONS + r"\{([^{}]*)\}")
CITE = re.compile(
    r"\\((?:(?:auto|foot|footfull|full|no|paren|smart|super|text|[cfp])?cite|"
    r"cite(?:t|p|alp|alt|num|author|title|year|yearpar|date|url|field))s?)\b\*?", re.I
)
ITEM = re.compile(r"\\bibitem\b" + OPTIONS + r"\{([^{}]+)\}")
ENTRY = re.compile(r"@(\w+)\s*[{(]\s*([^,\s]+)\s*,", re.I)
CHECKS = {
    "placeholder": re.compile(r"\b(?:TODO|FIXME|TBD|XXX)\b|\\todo\b(?=\s*(?:\{|\[|$))"),
    "dash (style only)": re.compile(r"---|—"),
    "table rule (style only)": re.compile(r"\\begin\{tabular\}\s*\{[^}]*\|"),
    "check phrasing": re.compile(
        r"\b(?:it is worth noting|it should be noted that|paradigm shift|"
        r"testament to|in the realm of|delve[ds]?|delving|seamless(?:ly)?)\b", re.I
    ),
}


SECTION = re.compile(r"\\section\b\s*\*?" + OPTIONS + r"\{")
HOSTED = re.compile(
    r"(?<![\w.@/-])(?:https?://)?(?:www\.)?(github\.com|huggingface\.co)/[\w-]+",
    re.I,
)


def section_titles(text):
    """Keep nested macro arguments and escaped braces in literal titles."""
    for start in SECTION.finditer(text):
        depth = 1
        chars = iter(range(start.end(), len(text)))
        for i in chars:
            char = text[i]
            if char == "\\":
                next(chars, None)
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if not depth:
                    yield text[start.end():i]
                    break


def hosted_links(text, annotations):
    """Collect locations only; a repository can also be third-party work."""
    hits = set()
    for page, content in enumerate(text.split("\f"), 1):
        for host in HOSTED.findall(content):
            hits.add((page, host.lower()))
    for line in annotations.splitlines():
        parts = line.split(maxsplit=2)
        if len(parts) == 3 and parts[0].isdigit():
            match = HOSTED.match(parts[2])
            if match:
                hits.add((int(parts[0]), match[1].lower()))
    return [{"page": page, "host": host} for page, host in sorted(hits)]


def citation_keys(text):
    for command in CITE.finditer(text):
        pos = command.end()
        while (group := KEY_GROUP.match(text, pos)):
            for key in map(str.strip, group[1].split(",")):
                if key != "*" or command[1].lower() != "nocite":
                    yield key
            if not command[1].endswith("s"):
                break
            pos = group.end()


def uncomment(text: str) -> str:
    # Keep escaped percent signs and line numbers for diagnostics.
    return NON_PROSE.sub(lambda m: m["escaped"] or " " + "\n" * m[0].count("\n"), text)


class Audit:
    def __init__(self, args):
        self.args = args
        self.root = Path(args.paper_dir).expanduser().resolve()
        self.blockers = []
        self.incomplete = []
        self.advisories = []
        self.sources = {}
        self.bibs = set()
        self.citations = set()
        self.defined = Counter()
        self.no_date = set()
        self.hits = []
        self.inputs = set()

    def local(self, name, suffix="", origin=""):
        """Resolve literal references against the project root, including symlinks."""
        name = name.strip().strip('"')
        if not name or any(c in name for c in "\\#{}$"):
            self.incomplete.append(f"{origin} Cannot resolve dynamic path: {name}")
            return None
        path = self.root / name
        if suffix and not path.name.endswith(suffix) and not path.is_file():
            path = Path(f"{path}{suffix}")
        path = path.resolve()
        if not path.is_relative_to(self.root):
            self.blockers.append(f"{origin} Outside manuscript directory: {name}")
            return None
        if not path.is_file():
            self.blockers.append(f"{origin} Missing input: {name}")
            return None
        self.inputs.add(path)
        return path

    def scan(self, path, ancestors=()):
        if path is None:
            return
        label = str(path.relative_to(self.root))
        if path in ancestors:
            self.blockers.append(f"Recursive input: {label}")
            return
        if label in self.sources:
            return
        text = uncomment(path.read_text(encoding="utf-8", errors="replace"))
        text = text.partition(r"\end{document}")[0]
        self.sources[label] = list(section_titles(text))
        for number, line in enumerate(text.splitlines(), 1):
            for kind, pattern in CHECKS.items():
                hit = pattern.search(line)
                if hit:
                    self.hits.append(dict(file=label, line=number, kind=kind, match=hit[0]))
                    if kind == "placeholder":
                        self.blockers.append(f"{label}:{number} Unresolved {hit[0]}")
        for match in INPUT.finditer(text):
            name = next(group for group in match.groups() if group is not None)
            origin = f"{label}:{text.count(chr(10), 0, match.start()) + 1}"
            self.scan(self.local(name, ".tex", origin), ancestors + (path,))
        for match in RESOURCE.finditer(text):
            for name in match[1].split(","):
                bib = self.local(name, ".bib", label)
                if bib:
                    self.bibs.add(bib)
        for key in citation_keys(text):
            if "#" in key or "\\" in key:
                self.incomplete.append(f"{label}: dynamic citation requires manual review")
            elif key:
                self.citations.add(key)
            else:
                self.blockers.append(f"{label}: empty citation key")
        self.defined.update(key.strip() for key in ITEM.findall(text))

    def bibliography(self):
        for path in sorted(self.bibs):
            text = path.read_text(encoding="utf-8", errors="replace")
            text = re.sub(r"(?m)^\s*%[^\n]*", "", text)
            entries = list(ENTRY.finditer(text))
            for i, match in enumerate(entries):
                if match[1].lower() in {"comment", "string", "preamble"}:
                    continue
                key = match[2]
                self.defined[key] += 1
                end = entries[i + 1].start() if i + 1 < len(entries) else len(text)
                if not re.search(r'\b(?:year|date)\s*=\s*[{"]?\s*\d{4}', text[match.end():end], re.I):
                    self.no_date.add(key)

        missing = sorted(self.citations.difference(self.defined))
        duplicates = sorted(k for k, n in self.defined.items() if n > 1)
        undated = sorted(self.citations & self.no_date)
        if missing:
            self.blockers.append("Undefined citation keys: " + ", ".join(missing))
        if duplicates:
            self.advisories.append("Duplicate bibliography keys: " + ", ".join(duplicates))
        if undated:
            self.advisories.append("Verify publication dates: " + ", ".join(undated))
        return {
            "bib_files_checked": sorted(str(p.relative_to(self.root)) for p in self.bibs),
            "missing_in_bib": missing,
            "duplicate_keys": duplicates,
            "missing_year_keys": undated,
            "uncited_in_tex": sorted(set(self.defined) - self.citations),
        }

    def log(self, path):
        text = path.read_text(encoding="utf-8", errors="replace")
        warnings, errors, overfull = [], [], []
        for line in text.splitlines():
            if line.startswith("!") or re.search(r"\b(?:LaTeX|Package \S+) Error:", line):
                errors.append(line)
            elif re.search(r"Overfull \\[hv]box", line):
                overfull.append(line)
            elif "Warning:" in line:
                warnings.append(line)
        if errors:
            self.blockers.append(f"{len(errors)} LaTeX errors; inspect log_audit.errors.")
        if re.search(r"(?:undefined (?:citations|references)|(?:Citation|Reference) [^\n]*undefined)", text, re.I):
            self.blockers.append("Unresolved references or citations in log.")
        if warnings:
            self.advisories.append(f"Review {len(warnings)} LaTeX warnings.")
        if overfull:
            self.advisories.append(f"Inspect {len(overfull)} overfull boxes at print size.")
        pages = re.search(r"Output written on .*?\((\d+) pages?\b", text, re.S)
        if not pages:
            self.incomplete.append("Cannot confirm successful build from log.")
        return dict(log_pages=int(pages[1]) if pages else None,
                    errors=errors, warnings=warnings, overfull_boxes=overfull)

    def poppler(self, tool, *args):
        try:
            proc = subprocess.run([tool, *args], capture_output=True, encoding="utf-8",
                                  errors="replace", timeout=60)
        except (OSError, subprocess.TimeoutExpired) as err:
            self.incomplete.append(f"{tool} unavailable: {err}")
            return ""
        if proc.returncode or not proc.stdout.strip():
            self.incomplete.append(f"{tool} failed or returned no data.")
            return ""
        return proc.stdout

    def pdf(self, path):
        info = self.poppler("pdfinfo", path)
        result = {"anonymity_checked": False}
        count = re.search(r"^Pages:\s*(\d+)", info, re.M)
        if count:
            total = result["pages"] = int(count[1])
            body = self.args.body_pages
            limit = self.args.max_pages
            if body is not None and body > total:
                self.incomplete.append("Manual body count exceeds PDF page count.")
            elif self.args.page_scope == "body" and body is None and total > limit:
                self.incomplete.append("Verify the last body page and provide --body-pages.")
            elif (body or total) > limit:
                self.blockers.append(f"Page limit exceeded ({body or total} > {limit}).")
        elif info:
            self.incomplete.append("No page count in pdfinfo output.")

        fonts = self.poppler("pdffonts", path)
        rows = fonts.splitlines()[2:]
        if fonts and (len(fonts.splitlines()) < 2 or "emb" not in fonts.splitlines()[0]):
            self.incomplete.append("Unrecognized pdffonts header.")
        unembedded, type3 = [], []
        for line in rows:
            cols = line.split()
            if len(cols) < 6 or cols[-5] not in {"yes", "no"}:
                self.incomplete.append("Unrecognized pdffonts record.")
                continue
            if cols[-5] == "no":
                unembedded.append(cols[0])
            if "Type 3" in line:
                type3.append(cols[0])
        result.update(total_font_objects=len(rows), unembedded_fonts=unembedded, type3_fonts=type3)
        if unembedded:
            self.blockers.append("Unembedded fonts: " + ", ".join(unembedded))
        if type3:
            self.advisories.append("Verify Type 3 fonts against venue rules: " + ", ".join(type3))

        if self.args.stage == "review":
            text = self.poppler("pdftotext", path, "-")
            annotations = self.poppler("pdfinfo", "-url", path)
            links = result["hosted_links"] = hosted_links(text, annotations)
            if links:
                self.advisories.append(
                    "Check hosted links for author identification; see pdf_audit.hosted_links."
                )
            terms = [t.strip().casefold() for t in self.args.extra_blind_terms.split(",") if t.strip()]
            fields = dict(re.findall(r"^(Author|Title|Subject|Keywords):[ \t]*(.*)$", info, re.M))
            author = fields.get("Author", "").strip()
            if author and not re.fullmatch(r"anonymous(?: authors?| submission)?|anon\.?", author, re.I):
                self.blockers.append("Check non-anonymous PDF Author metadata.")
            body = re.split(r"^\s*(?:references|bibliography|参考文献)\s*$", text,
                            maxsplit=1, flags=re.I | re.M)[0]
            body = " ".join(body.casefold().split())
            if re.search(r"\backnowledgements?\b|\backnowledgments?\b|\bgrant no\.", body):
                self.advisories.append("Check acknowledgments or funding text for identifying details.")
            for term in terms:
                if term in body or any(term in v.casefold() for v in fields.values()):
                    self.blockers.append(f"Review anonymity match in PDF text or metadata: {term}")
            result["anonymity_checked"] = bool(info and text)
        return result

    def run(self):
        args = self.args
        self.scan(self.local(args.tex))
        for kind, n in Counter(h["kind"] for h in self.hits).items():
            if kind != "placeholder":
                self.advisories.append(f"{kind}: {n} lines; see tex_audit.hits.")
        bib = self.bibliography()
        pdf_path = Path(args.pdf) if args.pdf else Path(args.tex).with_suffix(".pdf")
        results = {}
        newest = max((p.stat().st_mtime for p in self.inputs), default=0)
        for kind, path, check in [("log", pdf_path.with_suffix(".log"), self.log),
                                  ("pdf", pdf_path, self.pdf)]:
            path = (self.root / path).resolve()
            results[kind] = {}
            if not path.is_relative_to(self.root) or not path.is_file():
                self.incomplete.append(f"Missing or out-of-project {kind} file.")
                continue
            self.inputs.add(path)
            if path.stat().st_mtime < newest:
                self.incomplete.append(f"Recompile: {kind} predates a source file.")
            results[kind] = check(path)
        pages = results["pdf"].get("pages")
        log_pages = results["log"].get("log_pages")
        if pages and log_pages and pages != log_pages:
            self.incomplete.append("PDF and log page counts disagree.")

        status = "FAIL" if self.blockers else "INCOMPLETE" if self.incomplete else "PASS"
        report = {
            "report_type": "paper-preflight",
            "stage": args.stage, "page_scope": args.page_scope,
            "max_pages_budget": args.max_pages, "body_pages": args.body_pages,
            "tex_audit": {"files_and_sections": self.sources, "hits": self.hits,
                          "cited_keys": sorted(self.citations)},
            "bib_audit": bib, "log_audit": results["log"], "pdf_audit": results["pdf"],
            "verdict": {"status": status, "blockers": self.blockers,
                        "incomplete": self.incomplete, "advisories": self.advisories},
        }
        out = Path(args.output).expanduser()
        if out.suffix.lower() != ".json" or out.is_symlink() or out.resolve() in self.inputs:
            raise ValueError("Use a separate .json output file, not an input or symbolic link.")
        if out.exists():
            with out.open("rb") as old:
                header = old.read(80)
            if header and not header.startswith(b'{\n  "report_type": "paper-preflight",'):
                raise ValueError("Output already exists and is not a preflight report.")
        out.parent.mkdir(parents=True, exist_ok=True)
        # Atomic replacement also avoids modifying any other hard link to a report.
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=out.parent, delete=False) as tmp:
            json.dump(report, tmp, indent=2, ensure_ascii=False)
            tmp.write("\n")
        Path(tmp.name).replace(out)
        print(f"[{status}] mechanical checks: blockers={len(self.blockers)}, "
              f"incomplete={len(self.incomplete)}, advisories={len(self.advisories)}. See {out}")
        return {"PASS": 0, "FAIL": 1, "INCOMPLETE": 2}[status]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    audit = commands.add_parser("audit", help="Check a compiled LaTeX manuscript")
    audit.add_argument("--paper-dir", required=True, help="Project root for all inputs")
    audit.add_argument("--tex", default="main.tex", help="Main source relative to project root")
    audit.add_argument("--pdf", help="PDF relative to project root; log must have matching stem")
    audit.add_argument("--stage", choices=["review", "camera-ready"], default="review",
                       help="Only review mode checks anonymity")
    audit.add_argument("--extra-blind-terms", default="", help="Comma-separated identifiers")
    audit.add_argument("--max-pages", required=True, type=int, help="Verified venue limit")
    audit.add_argument("--page-scope", choices=["total", "body"], default="total")
    audit.add_argument("--body-pages", type=int, help="Verified body count if references excluded")
    audit.add_argument("--output", required=True, help="Separate .json report path")
    args = parser.parse_args()
    if args.max_pages < 1 or (args.body_pages is not None and
                             (args.page_scope != "body" or args.body_pages < 1)):
        parser.error("Use positive page counts and specify --body-pages only for --page-scope body.")
    try:
        return Audit(args).run()
    except (OSError, ValueError, RuntimeError) as err:
        print(f"[INCOMPLETE] {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
