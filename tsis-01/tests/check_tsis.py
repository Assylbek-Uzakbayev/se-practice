#!/usr/bin/env python3
"""
check_tsis.py - the TSIS #01 checker. DO NOT EDIT: the grader runs its own copy over your files.

    python tests/check_tsis.py          # from inside tsis-01/
    python tests/check_tsis.py --json   # machine-readable, for the grading pipeline

What it checks (26 checks):

    W1-W6    site/: an entry page and a README; clean; no student ID or phone number (in site/ or
             the public URL); AGENTS.md or an equivalent; three languages; UTF-8, titles, alt texts
    D1-D2    design/: the two diagrams as PlantUML or Mermaid source; desktop and mobile wireframes
    E1-E2    evidence/: launch screenshots (desktop, mobile); one per language
    A1       ai-evidence.md: 6+ complete exchanges covering the six phases
    L1-L15   report.md: setup, requirements, stories, backlog and checkpoints, content and privacy,
             design, the first version, translations, traceability, tests, user testing, security,
             the agentic review, the launch record, the reflection

It never runs your website, never opens your URL and never talks to an assistant. It reads files.
A clean run is the floor, not the grade: the defence is where the website is judged.

Verdicts:
    PASS   the check found what it was looking for
    FAIL   the content is there but wrong, or not enough of it
    ERROR  it could not check: a file, a folder or a section is missing

Exit codes: 0 = no FAIL and no ERROR - 1 = at least one FAIL or ERROR - 3 = wrong directory.
Standard library only.
"""

import argparse
import json
import os
import re
import struct
import sys

SITE = "site"
DESIGN = "design"
EVIDENCE = "evidence"
REPORT = "report.md"
AI_EVIDENCE = "ai-evidence.md"

MAX_SITE_MB = 25
MIN_IMAGE_BYTES = 3000
WORDS_MIN, WORDS_MAX = 400, 600
MIN_FR, MIN_NFR, MIN_US, MIN_TESTS, MIN_EXCHANGES, MIN_ELEMENTS = 8, 6, 6, 12, 6, 8

IGNORED_DIRS = (".git", ".bolt", ".vscode", ".idea", "__pycache__", "node_modules", "dist", "build", "coverage",
                "venv", ".venv", "vendor", ".next", ".nuxt", ".cache")
IGNORED_FILES = (".gitkeep", ".DS_Store")
TEXT_EXT = (".html", ".htm", ".php", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
            ".css", ".scss", ".json", ".md", ".txt", ".yml", ".yaml", ".xml", ".twig")
MARKUP_EXT = (".html", ".htm", ".php", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".twig")
IMAGE_EXT = (".png", ".jpg", ".jpeg")
SECRET_LITERALS = re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|\bAIza[0-9A-Za-z_-]{30,}|\bgh[pousr]_[A-Za-z0-9]{30,}|"
                             r"\bAKIA[0-9A-Z]{16}\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bxox[baprs]-[A-Za-z0-9-]{20,}")
STUDENT_ID = re.compile(r"(?<![A-Za-z0-9])\d{2}[A-Za-z]\d{6}(?![A-Za-z0-9])")
KZ_PHONE = re.compile(r"(?<!\d)(?:\+7|8)[\s(.-]*7\d{2}[\s).-]*\d{3}[\s.-]*\d{2}[\s.-]*\d{2}(?!\d)")
LANGS = ("kk", "ru", "en", "de", "tt", "uk", "ug", "uz", "kaa", "ky", "tg", "tr", "az", "ja", "zh", "fr", "it", "es",
         "ko", "ar", "fa", "be", "hy", "ka", "mn", "pl")
INSTRUCTION_FILES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules", ".windsurfrules",
                     os.path.join(".github", "copilot-instructions.md"), os.path.join(".bolt", "prompt"))
INSTRUCTION_TOPICS = (("scope", r"scope|purpose|overview|about this"), ("commands", r"command|npm run|scripts?\b|how to run|build|deploy"),
                      ("conventions", r"convention|style|coding rules|code rules|guidelines"),
                      ("acceptance criteria", r"acceptance|AC-\d|definition of done|done when"))
QUALITIES = ("responsiv", "usab", "accessib", "privacy", "secur", "perform", "maintain")
QUALITY_NAMES = dict(zip(QUALITIES, ("responsiveness", "usability", "accessibility", "privacy", "security",
                                     "performance", "maintainability")))
TEST_CATEGORIES = (("navigation", r"navigat"), ("language switching", r"language|lang"), ("responsive layout", r"responsiv|layout|mobile"),
                   ("links", r"link"), ("forms", r"form"), ("accessibility", r"accessib|a11y"),
                   ("browser compatibility", r"browser|compatib"), ("error handling", r"error|failure|404"),
                   ("deployed-site", r"deploy|hosted|production|live"))
PHASES = ("planning", "implementation", "testing", "debugging", "refactoring", "review")
RISKS = ("oversharing", "copyright", "false claims", "bias", "account security")
ELEMENT_KINDS = ("navigation", "button", "validation", "metadata", "content")
DECISIONS = ("accepted", "corrected", "rejected")
SECURITY_AREAS = ("https", "input validation", "secret handling", "authentication", "graceful failure", "backup")
DEPLOYED_CHECKS = ("every language", "every navigation", "every asset", "every form", "mobile")
CHECKPOINTS = ("cp1", "cp2", "cp3", "cp4", "cp5")

TITLES = {
    "W1": "site/: an entry page and a README",
    "W2": "site/ is clean: no .env, node_modules, nested .git or keys; under %d MB" % MAX_SITE_MB,
    "W3": "no student ID or phone number in site/ or in the public URL",
    "W4": "site/: AGENTS.md or an equivalent: scope, commands, conventions, acceptance criteria",
    "W5": "site/: English and two more languages declared",
    "W6": "site/: UTF-8, a page title, an alt text on every image",
    "D1": "design/: a use-case or sequence and a component or class diagram, as source",
    "D2": "design/: desktop and mobile wireframes",
    "E1": "evidence/: launch screenshots, desktop and mobile",
    "E2": "evidence/: one screenshot per language",
    "A1": "ai-evidence.md: %d+ complete exchanges covering the six phases" % MIN_EXCHANGES,
    "L1": "report 1: platform (free), assistant, model, stack, languages, hosting",
    "L2": "report 2.1-2.2: the baseline; %d+ FR; %d+ NFR covering the seven qualities" % (MIN_FR, MIN_NFR),
    "L3": "report 2.3: %d+ stories; Given / When / Then criteria for each" % MIN_US,
    "L4": "report 2.4-2.5: a prioritized backlog in 2+ iterations; checkpoints CP1-CP5",
    "L5": "report 3: inventory with sources, details classified, five risks, contact",
    "L6": "report 4: sitemap, wireframes, diagrams, architecture, 2+ decisions, reuse",
    "L7": "report 5: the first output's commit, the initial prompt, the clean-up",
    "L8": "report 6: %d+ elements in every language; review and encoding" % MIN_ELEMENTS,
    "L9": "report 7.1: every acceptance criterion traced to a test and a result",
    "L10": "report 7.2: %d+ executed tests in the nine categories" % MIN_TESTS,
    "L11": "report 7.3-7.4: automated checks with output; a test with another person",
    "L12": "report 7.5: HTTPS, validation, secrets, authentication, failure, backup",
    "L13": "report 8: context, the review prompt, 3 accepted / 1 corrected / 1 rejected",
    "L14": "report 9.1-9.2: URL over HTTPS, commit, tag, date; checks on the deployed site",
    "L15": "report 10: the reflection, %d-%d words" % (WORDS_MIN, WORDS_MAX),
}
ORDER = list(TITLES)

# --------------------------------------------------------------------------- small helpers

class Results:
    def __init__(self):
        self.rows = []

    def add(self, cid, verdict, message):
        self.rows.append({"id": cid, "title": TITLES[cid], "verdict": verdict, "message": message})

    def counts(self):
        return {v: sum(1 for r in self.rows if r["verdict"] == v) for v in ("PASS", "FAIL", "ERROR")}


def read(path):
    try:
        return open(path, encoding="utf-8", errors="replace").read()
    except (OSError, TypeError):
        return None


def rel(path):
    return path.replace(os.sep, "/") if path else path


def walk_files(root):
    if not os.path.isdir(root):
        return
    for here, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED_DIRS)
        for name in sorted(files):
            if name not in IGNORED_FILES:
                yield os.path.join(here, name)


def norm(text):
    text = (text or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"[‐-―]", "-", text)
    return re.sub(r"\s+", " ", text).strip()


def image_info(path):
    """(width, height) for a real PNG or JPEG, else None."""
    try:
        data = open(path, "rb").read()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) > 24:
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                i += 2
                continue
            length = struct.unpack(">H", data[i + 2:i + 4])[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return (w, h)
            i += 2 + length
    return None


# --------------------------------------------------------------------------- report.md parsing

PLACEHOLDER = re.compile(r"\(paste here\)|^<.*>$|yes / no|\(the commit hash\)", re.I)


def sections(text):
    """{'1': body, '6.1': body, ...} - split on the numbered '## N.' and '### N.M' headings."""
    out, current = {}, None
    for line in text.splitlines():
        m = re.match(r"^#{2,3}\s+(\d+(?:\.\d+)?)[.\s]", line)
        if m:
            current = m.group(1)
            out[current] = []
            top = current.split(".")[0]
            if top != current:
                out.setdefault(top, [])
        elif current is not None:
            out[current].append(line)
            top = current.split(".")[0]
            if top != current:
                out[top].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def table_rows(body):
    rows, lines = [], [l.strip() for l in (body or "").splitlines()]
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c) and any(cells):
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if nxt.startswith("|") and re.match(r"^\|[\s:|-]+\|?$", nxt):
            continue
        rows.append(cells)
    return rows


def keyed(body):
    """{first cell, lower case: row} for a two-column table."""
    return {clean_cell(r[0]).lower(): r for r in table_rows(body) if r}


def row_for(rows, key):
    return next((v for k, v in rows.items() if k.startswith(key)), None)


def clean_cell(cell):
    return re.sub(r"<!--.*?-->", "", cell or "").strip().strip("*`").strip()


def useful(cell):
    cell = clean_cell(cell)
    return bool(cell) and not PLACEHOLDER.search(cell)


def words_in(cell):
    return len(re.findall(r"[^\W_]+", clean_cell(cell)))


def blocks(body):
    return re.findall(r"```[^\n]*\n(.*?)```", body or "", re.S)


def strip_comments(body):
    return re.sub(r"<!--.*?-->", " ", body or "", flags=re.S)


def word_count(body):
    body = strip_comments(body)
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    body = "\n".join(l for l in body.splitlines() if not l.lstrip().startswith((">", "|", "#")))
    return len(re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", body))


def after_marker(body, marker="Write below this line"):
    return body.split(marker, 1)[1] if marker in (body or "") else (body or "")


def as_int(cell):
    m = re.match(r"^\s*(\d+)\s*$", clean_cell(cell))
    return int(m.group(1)) if m else None


def real_block(text, lines=1):
    text = (text or "").strip()
    return bool(text) and not PLACEHOLDER.search(text) and len([l for l in text.splitlines() if l.strip()]) >= lines


# --------------------------------------------------------------------------- W: the website


def site_files():
    return list(walk_files(SITE))


def site_text_files():
    out = []
    for p in site_files():
        if p.lower().endswith(TEXT_EXT) and os.path.getsize(p) < 2 * 1024 * 1024:
            out.append((p, read(p) or ""))
    return out


def lang_codes(texts, files):
    """Language codes the site declares: lang / hreflang attributes, locale files and folders, i18n keys."""
    found = set()
    codes = "|".join(LANGS)
    for _, text in texts:
        found.update(m.lower() for m in re.findall(r"""(?<![\w-])(?:hreflang|lang)\s*=\s*["'{]?\s*["']?(%s)(?:-[A-Za-z]{2})?["'}\s>]""" % codes, text))
        found.update(m.lower() for m in re.findall(r"""(?m)^\s*["']?(%s)["']?\s*:\s*[{\[]""" % codes, text))
    for p in files:
        parts = rel(os.path.relpath(p, SITE)).lower().split("/")
        stem = os.path.splitext(parts[-1])[0]
        if stem in LANGS and parts[-1].endswith((".json", ".js", ".ts", ".yml", ".yaml", ".php", ".html", ".po")):
            found.add(stem)
        found.update(d for d in parts[:-1] if d in LANGS)
    return found


def check_site(res, measured, sec):
    files = site_files()
    measured["site_files"] = len(files)
    texts = site_text_files()
    entry = [p for p in files if os.path.basename(p).lower() in ("index.html", "index.htm", "index.php")]
    pkg = [p for p in files if os.path.basename(p) == "package.json"]
    readme = next((p for p in files if os.path.basename(p).lower().startswith("readme") and
                   rel(os.path.dirname(p)).count("/") <= 1), None)
    if not files:
        for cid in ("W1", "W2", "W3", "W4", "W5", "W6"):
            res.add(cid, "ERROR", "site/ is empty - the released source goes there (README section 3)")
        return
    miss = ([] if entry or pkg else ["an index.html / index.php, or the project's package.json"]) + \
           ([] if readme else ["a README.md"])
    res.add("W1", "FAIL" if miss else "PASS", "site/ needs " + " and ".join(miss) if miss
            else "%s, %s" % (rel(entry[0] if entry else pkg[0]), rel(readme)))

    probs, size = [], 0
    for here, dirs, names in os.walk(SITE):
        for d in list(dirs):
            if d in ("node_modules", ".git", "venv", ".venv"):
                probs.append("%s/%s must not be committed" % (rel(here), d))
                dirs.remove(d)
        for n in names:
            p = os.path.join(here, n)
            if n == ".env" or (n.startswith(".env.") and n not in (".env.example", ".env.sample")):
                probs.append("%s must not be committed" % rel(p))
            try:
                size += os.path.getsize(p)
            except OSError:
                pass
    for p, text in texts:
        if SECRET_LITERALS.search(text):
            probs.append("a key-like string in %s" % rel(p))
    if size > MAX_SITE_MB * 1024 * 1024:
        probs.append("site/ is %.1f MB - compress the photographs" % (size / 1048576.0))
    res.add("W2", "FAIL" if probs else "PASS", "; ".join(probs[:4]) if probs else "clean, %.1f MB" % (size / 1048576.0))

    leaks = []
    for p, text in texts:
        visible = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
        if STUDENT_ID.search(visible):
            leaks.append("a student ID in %s" % rel(p))
        if KZ_PHONE.search(visible):
            leaks.append("a phone number in %s" % rel(p))
    url = measured.get("url") or ""
    if url and STUDENT_ID.search(url):
        leaks.append("a student ID in the public URL")
    res.add("W3", "FAIL" if leaks else "PASS", "; ".join(leaks[:4]) if leaks else "no student ID or phone number found")

    inst = next((os.path.join(SITE, f) for f in INSTRUCTION_FILES if os.path.isfile(os.path.join(SITE, f))), None)
    if not inst:
        subs = [d for d in os.listdir(SITE) if os.path.isdir(os.path.join(SITE, d)) and d not in IGNORED_DIRS]
        if len(subs) == 1:
            inst = next((os.path.join(SITE, subs[0], f) for f in INSTRUCTION_FILES
                         if os.path.isfile(os.path.join(SITE, subs[0], f))), None)
    measured["instruction_file"] = rel(inst)
    if not inst:
        res.add("W4", "FAIL", "no AGENTS.md, CLAUDE.md, .cursorrules or .github/copilot-instructions.md in site/")
    else:
        text = read(inst) or ""
        lack = [name for name, pat in INSTRUCTION_TOPICS if not re.search(pat, text, re.I)]
        res.add("W4", "FAIL" if lack else "PASS", "%s does not cover: %s" % (rel(inst), ", ".join(lack)) if lack
                else "%s covers scope, commands, conventions, acceptance criteria" % rel(inst))

    codes = lang_codes(texts, files)
    measured["languages"] = sorted(codes)
    langs_row = clean_cell((row_for(keyed(sec.get("1", "")), "languages") or ["", ""])[1]) if sec else ""
    mother = bool(re.search(r"mother|native", langs_row, re.I))
    probs = []
    if "en" not in codes:
        probs.append("no English (lang=\"en\", en.json, /en/ ...)")
    for c, name in (("kk", "Kazakh"), ("ru", "Russian")):
        if c not in codes and not mother:
            probs.append("no %s (lang=\"%s\", %s.json, /%s/ ...)" % (name, c, c, c))
    if len(codes - {"en"}) < 2:
        probs.append("%d language(s) besides English, two needed" % len(codes - {"en"}))
    res.add("W5", "FAIL" if probs else "PASS", "; ".join(probs) if probs else "languages: " + ", ".join(sorted(codes)))

    markup = [(p, t) for p, t in texts if p.lower().endswith(MARKUP_EXT)]
    probs = []
    if not any(re.search(r"<meta[^>]+charset\s*=\s*[\"']?utf-8", t, re.I) for p, t in markup):
        probs.append("no <meta charset=\"utf-8\">")
    if not any(re.search(r"<title[\s>]|document\.title\s*=|<Helmet|useHead|metadata\s*=", t) for p, t in markup + texts):
        probs.append("no <title>")
    noalt = []
    for p, t in markup:
        for tag in re.findall(r"<img\b[^>]*>", t, re.I | re.S):
            if not re.search(r"\balt\s*=", tag):
                noalt.append(rel(p))
                break
    if noalt:
        probs.append("an <img> without alt in " + ", ".join(noalt[:3]))
    res.add("W6", "FAIL" if probs else "PASS", "; ".join(probs) if probs else "UTF-8, a title, every image with alt")


# --------------------------------------------------------------------------- D, E: design and evidence


def diagram_kinds(path):
    text = read(path) or ""
    low = text.lower()
    kinds = set()
    if "```mermaid" in low or path.lower().endswith((".mmd", ".mermaid")):
        if "sequencediagram" in low:
            kinds.add("behaviour")
        if "classdiagram" in low or "c4component" in low or "c4container" in low:
            kinds.add("structure")
        if re.search(r"(?m)^\s*(flowchart|graph)\b", low):
            name = os.path.basename(path).lower()
            kinds.add("structure" if "component" in name else "behaviour" if "use" in name else "")
    if "@startuml" in low:
        if re.search(r"\busecase\b|\(\s*[^)]+\)\s*as\b|^\s*actor\b.*\n(?:.*\n)*?.*\(", low, re.M) or \
                re.search(r"(?m)^\s*(participant|actor|boundary|control|entity)\b", low) and "->" in low:
            kinds.add("behaviour")
        if re.search(r"(?m)^\s*(abstract\s+)?class\s+\w|^\s*interface\s+\w|^\s*component\b|^\s*\[[^\]]+\]|^\s*package\b", low):
            kinds.add("structure")
    kinds.discard("")
    return kinds


def check_design(res, measured):
    files = list(walk_files(DESIGN))
    if not files:
        res.add("D1", "ERROR", "design/ is empty - the diagrams and wireframes go there (README section 7)")
        res.add("D2", "ERROR", "design/ is empty")
        return
    kinds, sources = set(), []
    for p in files:
        if p.lower().endswith((".puml", ".plantuml", ".pu", ".iuml", ".wsd", ".mmd", ".mermaid", ".md")):
            k = diagram_kinds(p)
            if k:
                sources.append(rel(p))
                kinds |= k
    measured["diagrams"] = sources
    lack = [n for n, k in (("a use-case or sequence diagram", "behaviour"), ("a component or class diagram", "structure"))
            if k not in kinds]
    res.add("D1", "FAIL" if lack else "PASS", "design/ needs, as PlantUML or Mermaid source: " + " and ".join(lack) if lack
            else "%d diagram source(s): %s" % (len(sources), ", ".join(sources[:3])))
    lack = []
    for which in ("desktop", "mobile"):
        cands = [p for p in files if os.path.basename(p).lower().startswith("wireframe-" + which)]
        ok = [p for p in cands if p.lower().endswith((".svg", ".puml", ".plantuml")) and os.path.getsize(p) > 200
              or p.lower().endswith(IMAGE_EXT) and os.path.getsize(p) >= MIN_IMAGE_BYTES and image_info(p)]
        if not ok:
            lack.append("wireframe-%s (.png, .jpg, .svg or a PlantUML salt .puml)" % which)
    res.add("D2", "FAIL" if lack else "PASS", "design/ needs " + " and ".join(lack) if lack else "desktop and mobile wireframes")


def shots(prefix):
    if not os.path.isdir(EVIDENCE):
        return []
    return [os.path.join(EVIDENCE, n) for n in sorted(os.listdir(EVIDENCE))
            if n.lower().startswith(prefix) and n.lower().endswith(IMAGE_EXT)
            and os.path.getsize(os.path.join(EVIDENCE, n)) >= MIN_IMAGE_BYTES and image_info(os.path.join(EVIDENCE, n))]


def check_evidence(res, measured):
    lack = [w for w in ("desktop", "mobile") if not shots("launch-" + w)]
    res.add("E1", "FAIL" if lack else "PASS", "no real screenshot evidence/launch-%s.png" % " or launch-".join(lack) if lack
            else "desktop and mobile launch screenshots")
    codes = set()
    for p in shots("lang-"):
        m = re.match(r"lang-([a-z]{2,3})\b", os.path.basename(p).lower())
        if m:
            codes.add(m.group(1))
    measured["language_screenshots"] = sorted(codes)
    res.add("E2", "PASS" if len(codes) >= 3 else "FAIL", "screenshots for " + ", ".join(sorted(codes)) if len(codes) >= 3
            else "evidence/lang-<code>.png for three languages (found %s)" % (", ".join(sorted(codes)) or "none"))


# --------------------------------------------------------------------------- A: ai-evidence.md


def check_ai_evidence(res, measured):
    text = read(AI_EVIDENCE)
    if text is None:
        res.add("A1", "ERROR", "ai-evidence.md not found")
        measured["exchanges"] = 0
        return
    parts = re.split(r"(?m)^##\s+Exchange\s+\d+\s*$", text)[1:]
    complete, phases, thin = 0, set(), []
    for i, part in enumerate(parts, 1):
        rows = keyed(part)
        phase = clean_cell((row_for(rows, "phase") or ["", ""])[1]).lower()
        ph = next((p for p in PHASES if p in phase), None)
        meta = all(row_for(rows, k) and len(row_for(rows, k)) > 1 and useful(row_for(rows, k)[1]) for k in ("tool", "date", "context"))
        bl = blocks(part)
        prompt = bl[0] if bl else ""
        response = bl[1] if len(bl) > 1 else ""
        evaluation = word_count(after_marker(part.split("### My evaluation", 1)[-1])) if "### My evaluation" in part else 0
        ok = ph and meta and real_block(prompt) and len(norm(prompt).split()) >= 10 and real_block(response) \
            and len(norm(response).split()) >= 30 and evaluation >= 20
        if ok:
            complete += 1
            phases.add(ph)
        elif any(useful(c) for r in rows.values() for c in r[1:]) or real_block(prompt):
            thin.append(str(i))
    measured["exchanges"] = complete
    probs = []
    if complete < MIN_EXCHANGES:
        probs.append("%d complete exchanges, %d needed (phase, tool, date, context, a prompt of 10+ words, "
                     "the response of 30+ words, an evaluation of 20+ words)" % (complete, MIN_EXCHANGES))
    lack = [p for p in PHASES if p not in phases]
    if lack:
        probs.append("no complete exchange for: " + ", ".join(lack))
    if thin:
        probs.append("incomplete: exchange " + ", ".join(thin[:4]))
    res.add("A1", "FAIL" if probs else "PASS", "; ".join(probs) if probs else "%d exchanges, all six phases" % complete)


# --------------------------------------------------------------------------- L: the report


def filled(rows, key, cols=1, words=1):
    r = row_for(rows, key)
    return bool(r) and len(r) > cols and all(useful(c) for c in r[1:cols + 1]) and words_in(r[1]) >= words


def ids_in(body, prefix, ncells=2):
    """{ID: row} for rows whose first cell is PREFIX-NN and whose other cells are filled."""
    out = {}
    for r in table_rows(body):
        cid = clean_cell(r[0]).upper().replace(" ", "")
        if re.match(r"^%s-?\d{1,2}$" % prefix, cid) and len(r) >= ncells and all(useful(c) for c in r[1:ncells]):
            out[re.sub(r"^(%s)-?(\d+)$" % prefix, lambda m: "%s-%02d" % (m.group(1), int(m.group(2))), cid)] = r
    return out


def check_setup(res, measured, sec):
    rows = keyed(sec.get("1", ""))
    lack = [k for k in ("vibe-coding platform", "assistant", "exact model", "stack", "languages", "hosting") if not filled(rows, k)]
    plan = row_for(rows, "vibe-coding platform")
    if plan and len(plan) > 1 and useful(plan[1]) and not re.search(r"\bfree\b", plan[1], re.I):
        lack.append("the plan must be free, and say so")
    res.add("L1", "FAIL" if lack else "PASS", "section 1 needs: " + ", ".join(lack) if lack else "setup recorded")


def check_requirements(res, measured, sec):
    probs = []
    rows = keyed(sec.get("2.1", ""))
    lack = [k for k in ("target audience", "user goals", "scope", "constraints", "risks", "exclusions") if not filled(rows, k)]
    if lack:
        probs.append("2.1: " + ", ".join(lack))
    fr = ids_in(sec.get("2.2", ""), "FR")
    nfr = ids_in(sec.get("2.2", ""), "NFR", 3)
    measured["functional_requirements"], measured["nonfunctional_requirements"] = len(fr), len(nfr)
    if len(fr) < MIN_FR:
        probs.append("2.2: %d FR, %d needed" % (len(fr), MIN_FR))
    if len(nfr) < MIN_NFR:
        probs.append("2.2: %d NFR, %d needed" % (len(nfr), MIN_NFR))
    covered = " ".join(clean_cell(r[1]).lower() for r in nfr.values())
    lack = [QUALITY_NAMES[q] for q in QUALITIES if q not in covered]
    if nfr and lack:
        probs.append("2.2: no NFR for " + ", ".join(lack))
    res.add("L2", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "baseline, %d FR, %d NFR, seven qualities" % (len(fr), len(nfr)))

    us = ids_in(sec.get("2.3", ""), "US")
    acs = ids_in(sec.get("2.3", ""), "AC", 5)
    measured["user_stories"], measured["acceptance_criteria"] = len(us), len(acs)
    measured["ac_ids"] = sorted(acs)
    probs = []
    if len(us) < MIN_US:
        probs.append("%d stories, %d needed" % (len(us), MIN_US))
    bad = [a for a, r in acs.items() if not re.search(r"\bUS-?\d", r[1], re.I)]
    if bad:
        probs.append("%s: name the story" % ", ".join(bad[:3]))
    stories_with_ac = set(re.sub(r"US-?(\d+)", lambda m: "US-%02d" % int(m.group(1)), clean_cell(r[1]).upper())
                          for r in acs.values())
    lack = [u for u in sorted(us) if u not in stories_with_ac]
    if us and lack:
        probs.append("no Given / When / Then criterion for " + ", ".join(lack[:4]))
    res.add("L3", "FAIL" if probs else "PASS", "section 2.3: " + "; ".join(probs) if probs
            else "%d stories, %d criteria" % (len(us), len(acs)))


def check_plan(res, measured, sec):
    probs = []
    items = [r for r in table_rows(sec.get("2.4", "")) if len(r) >= 5 and useful(r[0]) and useful(r[1])
             and clean_cell(r[0]).lower() != "item" and clean_cell(r[2]).lower() in ("must", "should", "could", "won't", "wont")
             and as_int(r[3]) is not None]
    iterations = set(as_int(r[3]) for r in items)
    if len(items) < 3 or len(iterations) < 2:
        probs.append("2.4: 3+ items with must / should / could and an iteration number, 2+ iterations (found %d items, %d iterations)"
                     % (len(items), len(iterations)))
    rows = keyed(sec.get("2.5", ""))
    bad = []
    for cp in CHECKPOINTS:
        r = row_for(rows, cp)
        if not r or len(r) < 5 or not useful(r[1]) or not re.search(r"\b[0-9a-f]{7,40}\b", clean_cell(r[2])) or not useful(r[4]):
            bad.append(cp.upper())
    if bad:
        probs.append("2.5: the date, the commit hash and what changed for " + ", ".join(bad))
    res.add("L4", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "%d backlog items in %d iterations; five checkpoints" % (len(items), len(iterations)))


def check_content(res, sec):
    probs = []
    inv = [r for r in table_rows(sec.get("3.1", "")) if len(r) >= 6 and useful(r[0]) and clean_cell(r[0]).lower() != "item"
           and useful(r[4]) and useful(r[5])]
    if len(inv) < 5:
        probs.append("3.1: 5+ items, each with its source and owner and its licence or permission (found %d)" % len(inv))
    det = [r for r in table_rows(sec.get("3.2", "")) if len(r) >= 3 and useful(r[0]) and clean_cell(r[0]).lower() != "detail"
           and clean_cell(r[1]).lower() in ("public", "private", "omitted") and useful(r[2])]
    if len(det) < 5 or not any(clean_cell(r[1]).lower() == "omitted" for r in det):
        probs.append("3.2: 5+ details as public / private / omitted, at least one omitted (found %d)" % len(det))
    rows = keyed(sec.get("3.3", ""))
    lack = [k for k in RISKS if not filled(rows, k, 2)]
    if lack:
        probs.append("3.3: " + ", ".join(lack))
    if word_count(after_marker(sec.get("3.4", ""))) < 8:
        probs.append("3.4: the contact method and why it is safe (8+ words)")
    res.add("L5", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "%d items, %d details, five risks, contact" % (len(inv), len(det)))


def check_design_report(res, sec):
    probs = []
    if not any(real_block(b, 3) for b in blocks(sec.get("4.1", ""))):
        probs.append("4.1: the sitemap (3+ lines)")
    rows = keyed(sec.get("4.1", ""))
    if not (filled(rows, "desktop") and filled(rows, "mobile")):
        probs.append("4.1: the wireframe files")
    rows = keyed(sec.get("4.2", ""))
    if not (row_for(rows, "behaviour") and len(row_for(rows, "behaviour")) > 2 and useful(row_for(rows, "behaviour")[2])
            and row_for(rows, "structure") and len(row_for(rows, "structure")) > 2 and useful(row_for(rows, "structure")[2])):
        probs.append("4.2: the two diagram files")
    rows = keyed(sec.get("4.3", ""))
    lack = [k for k in ("page or component", "navigation", "language switching", "storage") if not filled(rows, k, 1, 4)]
    if lack:
        probs.append("4.3: 4+ words for " + ", ".join(lack))
    dec = [r for r in table_rows(sec.get("4.4", "")) if len(r) >= 4 and re.match(r"^\d+$", clean_cell(r[0]))
           and all(useful(c) for c in r[1:4])]
    if len(dec) < 2:
        probs.append("4.4: 2+ decisions with the alternative and the trade-off (found %d)" % len(dec))
    reuse = [r for r in table_rows(sec.get("4.5", "")) if r and clean_cell(r[0]).lower() != "component" and useful(r[0])]
    if not reuse or not all(clean_cell(r[0]).lower() == "none" or (len(r) >= 3 and useful(r[2])) for r in reuse):
        probs.append("4.5: each reused component with its licence, or none")
    res.add("L6", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "sitemap, wireframes, diagrams, architecture, %d decisions, reuse" % len(dec))


def check_first_version(res, sec):
    probs = []
    body = strip_comments(sec.get("5.1", ""))
    m = re.search(r"committed unchanged:\**\s*\**\s*`?([0-9a-f]{7,40})\b", body)
    if not m:
        probs.append("5.1: the commit hash of the first output")
    b = blocks(sec.get("5.1", ""))
    if not b or not real_block(b[0]) or len(norm(b[0]).split()) < 30:
        probs.append("5.1: the exact initial prompt (30+ words)")
    rows = keyed(sec.get("5.2", ""))
    lack = [k for k in ("unused code", "placeholder", "fabricated", "exposed secrets", "unnecessary packages") if not filled(rows, k)]
    if lack:
        probs.append("5.2: " + ", ".join(lack))
    res.add("L7", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs else "first output %s, prompt, clean-up" % m.group(1))


def check_languages_report(res, sec):
    probs = []
    elems = [r for r in table_rows(sec.get("6.1", "")) if len(r) >= 5 and useful(r[0]) and clean_cell(r[0]).lower() != "element"
             and clean_cell(r[1]).lower() in ELEMENT_KINDS and all(useful(c) for c in r[2:5])]
    kinds = set(clean_cell(r[1]).lower() for r in elems)
    if len(elems) < MIN_ELEMENTS:
        probs.append("6.1: %d elements in all three languages, %d needed" % (len(elems), MIN_ELEMENTS))
    lack = [k for k in ELEMENT_KINDS[:4] if k not in kinds]
    if lack:
        probs.append("6.1: no element of kind " + ", ".join(lack))
    rows = keyed(sec.get("6.2", ""))
    lack = [k for k in ("how i reviewed", "how the switch", "lang", "utf-8") if not filled(rows, k, 1, 3)]
    if lack:
        probs.append("6.2: " + ", ".join(lack))
    res.add("L8", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "%d elements in three languages, review and encoding" % len(elems))


def check_testing(res, measured, sec):
    tests = {}
    cats = set()
    for r in table_rows(sec.get("7.2", "")):
        cid = clean_cell(r[0]).upper()
        if not re.match(r"^T-?\d{1,2}$", cid) or len(r) < 7:
            continue
        if not all(useful(c) for c in (r[1], r[2], r[3], r[4], r[6])) or clean_cell(r[5]).upper() not in ("PASS", "FAIL"):
            continue
        tests[re.sub(r"^T-?(\d+)$", lambda m: "T-%02d" % int(m.group(1)), cid)] = clean_cell(r[5]).upper()
        for name, pat in TEST_CATEGORIES:
            if re.search(pat, r[1], re.I):
                cats.add(name)
    measured["tests"] = len(tests)
    measured["tests_passed"] = sum(1 for v in tests.values() if v == "PASS")
    probs = []
    if len(tests) < MIN_TESTS:
        probs.append("%d executed tests (category, steps, expected, observed, PASS / FAIL, environment), %d needed"
                     % (len(tests), MIN_TESTS))
    lack = [n for n, _ in TEST_CATEGORIES if n not in cats]
    if lack:
        probs.append("no test in: " + ", ".join(lack))
    res.add("L10", "FAIL" if probs else "PASS", "section 7.2: " + "; ".join(probs) if probs
            else "%d tests, nine categories, %d PASS" % (len(tests), measured["tests_passed"]))

    want = set(measured.get("ac_ids") or [])
    traced, probs = set(), []
    for r in table_rows(sec.get("7.1", "")):
        cid = clean_cell(r[0]).upper().replace(" ", "")
        if not re.match(r"^AC-?\d{1,2}$", cid) or len(r) < 4:
            continue
        ac = re.sub(r"^AC-?(\d+)$", lambda m: "AC-%02d" % int(m.group(1)), cid)
        named = set(re.sub(r"T-?(\d+)", lambda m: "T-%02d" % int(m.group(1)), t.upper()) for t in re.findall(r"\bT-?\d{1,2}\b", r[2], re.I))
        if useful(r[1]) and named and clean_cell(r[3]).upper() in ("PASS", "FAIL"):
            if tests and not named & set(tests):
                probs.append("%s names %s, not a test in 7.2" % (ac, ", ".join(sorted(named))))
            traced.add(ac)
    lack = sorted(want - traced)
    if not want:
        probs.append("no acceptance criteria in 2.3 to trace")
    elif lack:
        probs.append("not traced to a test and a result: " + ", ".join(lack[:5]))
    res.add("L9", "FAIL" if probs else "PASS", "section 7.1: " + "; ".join(probs[:3]) if probs
            else "%d criteria traced" % len(traced))

    probs = []
    auto = [r for r in table_rows(sec.get("7.3", "")) if len(r) >= 3 and useful(r[0]) and clean_cell(r[0]).lower() != "tool"
            and useful(r[1]) and useful(r[2])]
    if not auto or not any(real_block(b, 2) for b in blocks(sec.get("7.3", ""))):
        probs.append("7.3: an automated check and its real output (2+ lines)")
    user = [r for r in table_rows(sec.get("7.4", "")) if len(r) >= 4 and useful(r[0]) and clean_cell(r[0]).lower() != "tester (role)"
            and all(useful(c) for c in r[1:4])]
    if not user:
        probs.append("7.4: a test with another person: what they tried, found, and what you corrected")
    res.add("L11", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs else "%d automated, %d user test(s)" % (len(auto), len(user)))

    rows = keyed(sec.get("7.5", ""))
    lack = [k for k in SECURITY_AREAS if not filled(rows, k, 2)]
    res.add("L12", "FAIL" if lack else "PASS", "section 7.5: status and evidence for " + ", ".join(lack) if lack
            else "six areas reviewed")


def check_review(res, measured, sec):
    probs = []
    rows = keyed(sec.get("8.1", ""))
    lack = [k for k in ("requirements", "repository map", "constraints", "relevant files") if not filled(rows, k)]
    if lack:
        probs.append("8.1: " + ", ".join(lack))
    b = blocks(sec.get("8.2", ""))
    sent = b[0] if b else ""
    if not real_block(sent) or len(norm(sent).split()) < 15:
        probs.append("8.2: the review prompt (15+ words)")
    else:
        lack = [n for n, pat in (("requirements", r"requirement|FR-|acceptance"), ("security", r"secur"),
                                 ("accessibility", r"accessib|a11y"), ("maintainability", r"maintain")) if not re.search(pat, sent, re.I)]
        if lack:
            probs.append("8.2: the prompt does not name " + ", ".join(lack))
    counts = dict.fromkeys(DECISIONS, 0)
    for r in table_rows(sec.get("8.3", "")):
        if len(r) >= 5 and re.match(r"^\d+$", clean_cell(r[0])) and useful(r[1]) and useful(r[3]) and useful(r[4]):
            d = clean_cell(r[2]).lower()
            if d in counts:
                counts[d] += 1
    measured.update({"suggestions_" + k: v for k, v in counts.items()})
    if counts["accepted"] < 3 or counts["corrected"] < 1 or counts["rejected"] < 1:
        probs.append("8.3: 3 accepted, 1 corrected, 1 rejected with reasons and evidence (found %d / %d / %d)"
                     % (counts["accepted"], counts["corrected"], counts["rejected"]))
    res.add("L13", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "context, review prompt, %d / %d / %d" % (counts["accepted"], counts["corrected"], counts["rejected"]))


def check_launch(res, measured, sec):
    probs = []
    rows = keyed(sec.get("9.1", ""))
    url = clean_cell((row_for(rows, "public url") or ["", ""])[1]) if row_for(rows, "public url") else ""
    m = re.search(r"https?://[^\s|<>`]+", url)
    measured["url"] = m.group(0).rstrip(".,)") if m else None
    if not m:
        probs.append("9.1: the public URL")
    elif not m.group(0).lower().startswith("https://"):
        probs.append("9.1: the public URL must be https://")
    commit = clean_cell((row_for(rows, "final commit") or ["", ""])[1]) if row_for(rows, "final commit") else ""
    c = re.search(r"\b[0-9a-f]{7,40}\b", commit)
    measured["final_commit"] = c.group(0) if c else None
    if not c:
        probs.append("9.1: the final commit hash")
    tag = row_for(rows, "release tag")
    measured["release_tag"] = clean_cell(tag[1]) if tag and len(tag) > 1 and useful(tag[1]) else None
    lack = [k for k in ("release tag", "launch date", "hosting limitations", "known limitations") if not filled(rows, k)]
    if lack:
        probs.append("9.1: " + ", ".join(lack))
    rows = keyed(sec.get("9.2", ""))
    bad = [k for k in DEPLOYED_CHECKS if not (row_for(rows, k) and len(row_for(rows, k)) > 1
                                                 and clean_cell(row_for(rows, k)[1]).upper() in ("PASS", "FAIL"))]
    if bad:
        probs.append("9.2: PASS or FAIL for " + ", ".join(bad))
    res.add("L14", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "%s, commit %s, deployed checks recorded" % (measured["url"], measured["final_commit"]))


def check_reflection(res, measured, sec):
    words = word_count(after_marker(sec.get("10", ""), "Write your reflection below this line"))
    measured["reflection_words"] = words
    ok = WORDS_MIN <= words <= WORDS_MAX
    res.add("L15", "PASS" if ok else "FAIL", "%d words" % words if ok
            else "section 10: %d words, the task asks for %d-%d" % (words, WORDS_MIN, WORDS_MAX))


# --------------------------------------------------------------------------- main


def run():
    res, measured = Results(), {}
    text = read(REPORT)
    sec = sections(text) if text is not None else {}
    if text is not None:
        check_launch(res, measured, sec)          # first: W3 reads the public URL
    check_site(res, measured, sec)
    check_design(res, measured)
    check_evidence(res, measured)
    check_ai_evidence(res, measured)
    if text is None:
        for cid in ORDER:
            if cid[0] == "L":
                res.add(cid, "ERROR", "report.md not found")
    else:
        check_setup(res, measured, sec)
        check_requirements(res, measured, sec)
        check_plan(res, measured, sec)
        check_content(res, sec)
        check_design_report(res, sec)
        check_first_version(res, sec)
        check_languages_report(res, sec)
        check_testing(res, measured, sec)
        check_review(res, measured, sec)
        check_reflection(res, measured, sec)
    res.rows = sorted(res.rows, key=lambda r: ORDER.index(r["id"]))
    return res, measured


def print_human(res, measured):
    counts = res.counts()
    print("TSIS #01 - vibe-coded personal website\n")
    width = max(len(r["title"]) for r in res.rows)
    for r in res.rows:
        print(("%-6s %-4s %-*s  %s" % (r["verdict"], r["id"], width, r["title"], r["message"])).rstrip())
    print("-" * 78)
    print("SUMMARY pass=%d fail=%d error=%d   (%d checks)"
          % (counts["PASS"], counts["FAIL"], counts["ERROR"], len(res.rows)))
    if counts["FAIL"] or counts["ERROR"]:
        print("Every FAIL or ERROR you keep goes in report.md section 9.3 and in submission.yml known_fails.")
        print("One you report and explain costs you nothing extra. One you hide costs the whole criterion.")
    else:
        print("Files and shape are clean. Whether the website and the evidence are right is the defence's question, not this.")


def main():
    parser = argparse.ArgumentParser(description="TSIS #01 checker - run from inside tsis-01/")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if not os.path.isdir("tests") and not os.path.exists(REPORT) and not os.path.isdir(SITE):
        message = "run this from inside your tsis-01/ folder:  cd tsis-01 && python tests/check_tsis.py"
        print(json.dumps({"ok": False, "error": message}) if args.json else "ERROR: " + message)
        return 3

    res, measured = run()
    counts = res.counts()
    ok = counts["FAIL"] == 0 and counts["ERROR"] == 0
    if args.json:
        print(json.dumps({"ok": ok, "counts": counts, "total": len(res.rows),
                          "rows": res.rows, "measured": measured}, ensure_ascii=False, indent=2))
    else:
        print_human(res, measured)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
