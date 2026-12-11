#!/usr/bin/env python3
"""
check_sis.py - the SIS #06 checker. DO NOT EDIT: the grader runs its own copy over your files.

    python tests/check_sis.py          # from inside sis-06/
    python tests/check_sis.py --json   # machine-readable, for the grading pipeline

What it checks (22 checks):

    C1-C3    code/: source files and a README with the run commands; clean; lowcode/: an export or
             a README saying why there is none
    E1-E2    evidence/: a real screenshot of each implementation
    L1-L17   report.md: setup, the description, acceptance criteria, the contract, the code-based
             structure, the low-code configuration, the eight-case suite, the read-only review, the
             findings, two fixes, the threat model, SAST / DAST / SCA, the times, the comparison,
             the release decision, the reflection, the AI appendix

It never runs your code, never opens your low-code app and never talks to an assistant. It reads
files, in any language. A clean run is the floor, not the grade.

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

CODE = "code"
LOWCODE = "lowcode"
EVIDENCE = "evidence"
REPORT = "report.md"

MAX_CODE_MB = 10
MIN_IMAGE_BYTES = 3000
DESC_MIN, DESC_MAX = 150, 250
WORDS_MIN, WORDS_MAX = 150, 200
MIN_CASES, MIN_FINDINGS, MIN_FIXES, MIN_EXCHANGES = 8, 5, 2, 2
SELECTION_MIN, DECISION_MIN, AGENT_MIN, NO_EXPORT_MIN = 40, 30, 30, 15

IGNORED_DIRS = (".git", ".bolt", ".vscode", ".idea", "__pycache__", "node_modules", "dist", "build", "coverage",
                "venv", ".venv", "env", "target", ".gradle", ".pytest_cache", ".mypy_cache")
IGNORED_FILES = (".gitkeep", ".DS_Store")
CODE_EXT = (".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".go", ".rs", ".cs", ".cpp", ".cc",
            ".c", ".h", ".hpp", ".rb", ".php", ".swift", ".dart", ".scala", ".vue", ".svelte", ".html", ".sql",
            ".sh", ".lua", ".ex", ".exs", ".fs", ".hs", ".clj", ".r", ".m")
SECRET_LITERALS = re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|\bAIza[0-9A-Za-z_-]{30,}|\bgh[pousr]_[A-Za-z0-9]{30,}|"
                             r"\bAKIA[0-9A-Z]{16}\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bxox[baprs]-[A-Za-z0-9-]{20,}")

AC_KINDS = {"normal": "normal", "invalid input": "invalid", "invalid": "invalid", "failure": "failure"}
CATEGORIES = ("normal", "boundary", "invalid", "repeated", "error")
VERDICTS = {"pass": "PASS", "fail": "FAIL", "simulated": "SIMULATED", "not run": "NOT RUN", "not-run": "NOT RUN"}
SIMULATED_WORDS = re.compile(r"simulat|mock|fake|hard-?coded|by hand|pretend", re.I)
AREAS = (("correct", "correctness"), ("secur", "security"), ("maintain", "maintainability"),
         ("fail", "failure handling"), ("error handling", "failure handling"), ("test", "testing"))
PROMPT_AREAS = (("correctness", r"correct"), ("security", r"secur"), ("maintainability", r"maintain"),
                ("testing", r"\btest"), ("failure handling", r"fail|error handling"))
LABELS = {"confirmed": "confirmed", "plausible": "plausible", "unverified": "plausible",
          "plausible / unverified": "plausible", "plausible/unverified": "plausible",
          "unsupported": "unsupported"}
RESULTS = ("ok", "issue", "n/a")
RELEASE = {"ready": "ready", "ready with conditions": "ready-with-conditions", "not ready": "not-ready"}
SELECTED = {"code-based": "code-based", "code based": "code-based", "low-code": "low-code", "low code": "low-code",
            "no-code": "low-code", "no code": "low-code"}
DIFF_PROMPT = "The diff (`git diff`), or `not feasible` and why:"
EXCHANGE_ROWS = ("tool and date", "exact model", "prompt", "output i used", "problems", "changes", "verification")

TITLES = {
    "C1": "code/: source files and a README with the run commands",
    "C2": "code/ and lowcode/ are clean: no .env, dependencies, nested .git or keys; code/ under %d MB" % MAX_CODE_MB,
    "C3": "lowcode/: an export, or a README saying why there is none",
    "E1": "evidence/: a real screenshot of the code-based version (code-...)",
    "E2": "evidence/: a real screenshot of the low-code version (lowcode-...)",
    "L1": "report 1: application, feature, starting version, stacks, assistant, model, environment",
    "L2": "report 2.1: user, problem, feature and scope, %d-%d words" % (DESC_MIN, DESC_MAX),
    "L3": "report 2.2: 4-6 acceptance criteria with kinds, invalid input and failure included",
    "L4": "report 2.3: the contract and 3+ examples with expected results",
    "L5": "report 3: validation, logic and output in code/ files; run commands; prompts, edits, decisions",
    "L6": "report 4: a free platform, the configuration, restrictions, what is simulated",
    "L7": "report 5: %d+ cases in the five categories, both sides, honest verdicts" % MIN_CASES,
    "L8": "report 6.1: a read-only review prompt naming the five areas, and the answer",
    "L9": "report 6.2: %d+ findings, each checked and labelled" % MIN_FINDINGS,
    "L10": "report 6.3-6.4: two confirmed findings fixed, diffs and re-tests",
    "L11": "report 7.1-7.2: the threat model and the five inspection areas",
    "L12": "report 7.3-7.4: SAST, DAST, SCA; agent permissions and prompt injection",
    "L13": "report 8.1: minutes per phase, for both versions",
    "L14": "report 8.2-8.3: the six-row matrix, pass counts as in 5; the selection",
    "L15": "report 9: the summary and a release decision that follows the rule",
    "L16": "report 10: the reflection, %d-%d words, and the next improvement" % (WORDS_MIN, WORDS_MAX),
    "L17": "report 11: %d+ complete AI exchanges" % MIN_EXCHANGES,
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

PLACEHOLDER = re.compile(r"\(paste here\)|\(write here[^)]*\)|^<.*>$|yes / no|Ready / Ready with conditions / Not ready|"
                         r"code-based / low-code|^\s*#\?\s*$", re.I)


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


def is_diff(text):
    return bool(re.search(r"(?m)^\s*-(?!--)\s*\S", text or "") and re.search(r"(?m)^\s*\+(?!\+\+)\s*\S", text or ""))


def real_block(text, lines=1):
    text = (text or "").strip()
    return bool(text) and not PLACEHOLDER.search(text) and len([l for l in text.splitlines() if l.strip()]) >= lines


def area_of(cell):
    low = clean_cell(cell).lower()
    for key, name in AREAS:
        if key in low:
            return name
    return None


def category_of(cell):
    low = clean_cell(cell).lower()
    return next((c for c in CATEGORIES if c in low), None)


def verdict_of(cell):
    return VERDICTS.get(clean_cell(cell).lower())


def names_code_file(cell):
    """True when the cell names a file that exists in code/ (code/logic.js, logic.js:14, ./ui.js)."""
    names = set(os.path.relpath(p, CODE).replace(os.sep, "/") for p in walk_files(CODE))
    bases = set(os.path.basename(n) for n in names)
    for tok in re.findall(r"[\w./-]+\.[A-Za-z0-9]{1,5}\b", clean_cell(cell)):
        tok = tok.lstrip("./")
        if tok.startswith("code/"):
            tok = tok[5:]
        if tok in names or os.path.basename(tok) in bases:
            return True
    return False


# --------------------------------------------------------------------------- C, E: the folders


def check_folders(res, measured):
    files = list(walk_files(CODE))
    measured["code_files"] = len(files)
    source = [p for p in files if p.lower().endswith(CODE_EXT)]
    # code/README.md, or the README of the one folder a downloaded zip unpacks into (code/<app>/README.md)
    tops = set(rel(os.path.dirname(p)) for p in files if os.path.basename(p).lower().startswith("readme"))
    subs = sorted(d for d in os.listdir(CODE) if os.path.isdir(os.path.join(CODE, d)) and d not in IGNORED_DIRS) \
        if os.path.isdir(CODE) else []
    homes = [CODE] + ([os.path.join(CODE, subs[0])] if len(subs) == 1 else [])
    readme = next((p for p in files if rel(os.path.dirname(p)) in [rel(h) for h in homes] and rel(os.path.dirname(p)) in tops
                   and os.path.basename(p).lower().startswith("readme")), None)
    if not files:
        res.add("C1", "ERROR", "code/ is empty or missing - the code-based implementation goes there (README section 6)")
    else:
        miss = [] if source else ["source files"]
        if not readme:
            miss.append("a README.md at code/")
        elif not any(b.strip() for b in blocks(read(readme))):
            miss.append("the build and run commands in a code block in %s" % rel(readme))
        res.add("C1", "FAIL" if miss else "PASS", "code/ needs " + " and ".join(miss) if miss
                else "%d source files, run commands in %s" % (len(source), rel(readme)))

    probs, size = [], 0
    for root in (CODE, LOWCODE):
        if not os.path.isdir(root):
            continue
        for here, dirs, names in os.walk(root):
            for d in list(dirs):
                if d in ("node_modules", "venv", ".venv", ".git", "target", ".gradle"):
                    probs.append("%s/%s must not be committed" % (rel(here), d))
                    dirs.remove(d)
            for n in names:
                p = os.path.join(here, n)
                if n == ".env" or (n.startswith(".env.") and n not in (".env.example", ".env.sample")):
                    probs.append("%s must not be committed" % rel(p))
                try:
                    if root == CODE:
                        size += os.path.getsize(p)
                    if os.path.getsize(p) < 2 * 1024 * 1024 and SECRET_LITERALS.search(read(p) or ""):
                        probs.append("a key-like string in %s" % rel(p))
                except OSError:
                    pass
    if size > MAX_CODE_MB * 1024 * 1024:
        probs.append("code/ is %.1f MB - source, config and docs only" % (size / 1048576.0))
    if not files:
        res.add("C2", "ERROR", "nothing to check until code/ holds the implementation")
    else:
        res.add("C2", "FAIL" if probs else "PASS", "; ".join(probs[:4]) if probs else "clean")

    low = list(walk_files(LOWCODE))
    measured["lowcode_files"] = [rel(p) for p in low[:10]]
    exports = [p for p in low if not os.path.basename(p).lower().startswith("readme")]
    note = next((p for p in low if os.path.basename(p).lower().startswith("readme")), None)
    if not low:
        res.add("C3", "ERROR", "lowcode/ is empty - the export, or a README.md saying why none exists (README section 7)")
    elif exports:
        res.add("C3", "PASS", "%d export file(s), e.g. %s" % (len(exports), rel(exports[0])))
    else:
        n = word_count(read(note))
        res.add("C3", "PASS" if n >= NO_EXPORT_MIN else "FAIL", "no export, %s says why" % rel(note) if n >= NO_EXPORT_MIN
                else "%s: say in %d+ words why the platform has no export (found %d)" % (rel(note), NO_EXPORT_MIN, n))

    for cid, prefix, what in (("E1", "code", "the code-based version"), ("E2", "lowcode", "the low-code version")):
        shots = []
        if os.path.isdir(EVIDENCE):
            shots = [os.path.join(EVIDENCE, n) for n in sorted(os.listdir(EVIDENCE))
                     if re.match(r"^%s[-_]" % prefix, n, re.I) and n.lower().endswith((".png", ".jpg", ".jpeg"))]
        good = [p for p in shots if os.path.getsize(p) >= MIN_IMAGE_BYTES and image_info(p)]
        if good:
            res.add(cid, "PASS", rel(good[0]) + (" (+%d more)" % (len(good) - 1) if len(good) > 1 else ""))
        elif shots:
            res.add(cid, "FAIL", "%s is not a real PNG or JPEG screenshot" % rel(shots[0]))
        else:
            res.add(cid, "FAIL", "no evidence/%s-....png of %s working" % (prefix, what))


# --------------------------------------------------------------------------- L: the report


def check_setup(res, measured, sec):
    rows = keyed(sec.get("1", ""))
    need = (("application", "the application"), ("the feature", "the feature"), ("starting version", "the starting version"),
            ("code-based stack", "the code-based stack"), ("low-code platform", "the low-code platform"),
            ("assistant", "the assistant"), ("exact model", "the exact model"), ("environment", "the environment"))
    lacking = [say for key, say in need if not (row_for(rows, key) and len(row_for(rows, key)) > 1 and useful(row_for(rows, key)[1]))]
    start = clean_cell((row_for(rows, "starting version") or ["", ""])[1]) if row_for(rows, "starting version") else ""
    m = re.search(r"\b[0-9a-f]{7,40}\b", start)
    measured["starting_version"] = "new" if re.match(r"^new\b", start, re.I) else (m.group(0) if m else None)
    if start and useful(start) and not measured["starting_version"]:
        lacking.append("the starting version as `new` or a commit hash")
    res.add("L1", "FAIL" if lacking else "PASS", "section 1 needs: " + ", ".join(lacking) if lacking else "setup recorded")


def check_requirements(res, measured, sec):
    n = word_count(after_marker(sec.get("2.1", "")))
    measured["description_words"] = n
    ok = DESC_MIN <= n <= DESC_MAX
    res.add("L2", "PASS" if ok else "FAIL", "%d words" % n if ok
            else "section 2.1: %d words, the task asks for %d-%d" % (n, DESC_MIN, DESC_MAX))

    acs, kinds = [], set()
    for r in table_rows(sec.get("2.2", "")):
        if len(r) >= 4 and re.match(r"^AC[1-6]$", clean_cell(r[0])) and useful(r[1]) and useful(r[3]):
            kind = AC_KINDS.get(clean_cell(r[2]).lower())
            if kind:
                acs.append(clean_cell(r[0]))
                kinds.add(kind)
    measured["acceptance_criteria"] = len(acs)
    probs = []
    if not 4 <= len(acs) <= 6:
        probs.append("4-6 criteria with a kind and how you check each (found %d)" % len(acs))
    for k, say in (("invalid", "invalid input"), ("failure", "failure")):
        if k not in kinds:
            probs.append("one of kind `%s`" % say)
    res.add("L3", "FAIL" if probs else "PASS", "section 2.2: " + "; ".join(probs) if probs
            else "%d criteria, invalid input and failure included" % len(acs))

    rows = keyed(sec.get("2.3", ""))
    probs = [part for part in ("inputs", "outputs", "rules", "error feedback")
             if not (row_for(rows, part) and len(row_for(rows, part)) > 1 and useful(row_for(rows, part)[1]))]
    examples = [r for r in table_rows(sec.get("2.3", "")) if len(r) >= 3 and re.match(r"^\d+$", clean_cell(r[0]))
                and useful(r[1]) and useful(r[2])]
    if len(examples) < 3:
        probs.append("3+ example rows with the expected result (found %d)" % len(examples))
    res.add("L4", "FAIL" if probs else "PASS", "section 2.3 needs: " + ", ".join(probs) if probs
            else "contract and %d examples" % len(examples))


def check_code_report(res, sec):
    probs = []
    rows = keyed(sec.get("3.1", ""))
    for part in ("input validation", "core logic", "user-facing output"):
        r = row_for(rows, part)
        if not r or len(r) < 3 or not useful(r[1]) or not useful(r[2]):
            probs.append("3.1: %s, its file and what it does" % part)
        elif not names_code_file(r[1]):
            probs.append("3.1: %s names \"%s\", not a file in code/" % (part, clean_cell(r[1])[:40]))
    if not any(real_block(b) for b in blocks(sec.get("3.2", ""))):
        probs.append("3.2: the build and run commands")
    if word_count(after_marker(sec.get("3.3", ""))) < 5:
        probs.append("3.3: the screenshot and what it shows")
    kinds, good = set(), 0
    for r in table_rows(sec.get("3.4", "")):
        if len(r) >= 4 and re.match(r"^\d+$", clean_cell(r[0])) and useful(r[2]) and useful(r[3]):
            k = clean_cell(r[1]).lower()
            if k in ("prompt", "edit", "decision"):
                kinds.add(k)
                good += 1
    if good < 3 or not {"prompt", "decision"} <= kinds:
        probs.append("3.4: 3+ rows, at least one prompt and one decision (found %d)" % good)
    res.add("L5", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "three parts located, commands, %d record rows" % good)


def check_lowcode_report(res, measured, sec):
    probs = []
    rows = keyed(sec.get("4.1", ""))
    for key in ("platform", "plan", "built-in ai", "export"):
        r = row_for(rows, key)
        if not r or len(r) < 2 or not useful(r[1]):
            probs.append("4.1: " + key)
    plan = row_for(rows, "plan")
    if plan and len(plan) > 1 and useful(plan[1]) and not re.search(r"\bfree\b", plan[1], re.I):
        probs.append("4.1: the plan must be a free one, and say so")
    rows = keyed(sec.get("4.2", ""))
    thin = [p for p in ("inputs", "rules", "outputs", "sample data", "expressions")
            if not (row_for(rows, p) and len(row_for(rows, p)) > 1 and useful(row_for(rows, p)[1]))]
    if thin:
        probs.append("4.2: " + ", ".join(thin))
    restr = [r for r in table_rows(sec.get("4.3", "")) if len(r) >= 2 and useful(r[0]) and useful(r[1])
             and clean_cell(r[0]).lower() != "restriction"]
    if not restr:
        probs.append("4.3: at least one restriction and its workaround")
    if word_count(after_marker(sec.get("4.4", ""))) < 1:
        probs.append("4.4: what is incomplete, mocked or simulated, or none")
    res.add("L6", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "free plan, configuration, %d restriction(s)" % len(restr))


def check_suite(res, measured, sec):
    cases, cats, probs = [], set(), []
    for r in table_rows(sec.get("5", "")):
        if len(r) < 8 or not re.match(r"^T\d{1,2}$", clean_cell(r[0])):
            continue
        cid = clean_cell(r[0])
        if not any(useful(c) for c in r[1:]):
            continue
        cat, vc, vl = category_of(r[1]), verdict_of(r[5]), verdict_of(r[7])
        miss = [n for n, ok in (("category", cat), ("input", useful(r[2])), ("expected", useful(r[3])),
                                ("code observed", useful(r[4])), ("code verdict", vc),
                                ("low-code observed", useful(r[6])), ("low-code verdict", vl)) if not ok]
        if miss:
            probs.append("%s: %s" % (cid, ", ".join(miss)))
            continue
        for side, obs, v in (("code", r[4], vc), ("low-code", r[6], vl)):
            if v == "PASS" and SIMULATED_WORDS.search(obs):
                probs.append("%s: a simulated %s result is counted as PASS" % (cid, side))
        cats.add(cat)
        cases.append((cid, vc, vl))
    measured["test_cases"] = len(cases)
    measured["code_pass"] = sum(1 for _, v, _ in cases if v == "PASS")
    measured["lowcode_pass"] = sum(1 for _, _, v in cases if v == "PASS")
    measured["code_failing"] = [c for c, v, _ in cases if v == "FAIL"]
    if len(cases) < MIN_CASES:
        probs.insert(0, "%d complete cases, %d needed" % (len(cases), MIN_CASES))
    lack = [c for c in CATEGORIES if c not in cats]
    if lack:
        probs.append("no case of category " + ", ".join(lack))
    res.add("L7", "FAIL" if probs else "PASS", "section 5: " + "; ".join(probs[:3]) +
            (" (+%d more)" % (len(probs) - 3) if len(probs) > 3 else "") if probs
            else "%d cases, five categories; code %d/%d, low-code %d/%d PASS"
            % (len(cases), measured["code_pass"], len(cases), measured["lowcode_pass"], len(cases)))


def check_review(res, sec):
    probs = []
    s61 = sec.get("6.1", "")
    if word_count(after_marker(s61).split("What you sent")[0]) < 10:
        probs.append("how it could make no changes, and what it was given (10+ words)")
    b = blocks(s61)
    sent = b[0] if b else ""
    if PLACEHOLDER.search(sent) or len(norm(sent).split()) < 15:
        probs.append("the prompt as sent (15+ words)")
    else:
        if not re.search(r"\b(?:not|never|don't|do not|without|no)\b[^.]{0,40}\b(?:modif|edit|chang|writ)", sent, re.I):
            probs.append("the prompt must say the assistant may not modify files")
        lack = [name for name, pat in PROMPT_AREAS if not re.search(pat, sent, re.I)]
        if lack:
            probs.append("the prompt does not name: " + ", ".join(lack))
    if len(b) < 2 or PLACEHOLDER.search(b[1]) or len(norm(b[1]).split()) < 50:
        probs.append("the answer (50+ words)")
    res.add("L8", "FAIL" if probs else "PASS", "section 6.1: " + "; ".join(probs) if probs
            else "read-only prompt with the five areas, answer pasted")


def check_findings(res, measured, sec):
    good, confirmed, probs = 0, set(), []
    for r in table_rows(sec.get("6.2", "")):
        if len(r) < 6 or not re.match(r"^\d+$", clean_cell(r[0])):
            continue
        n = clean_cell(r[0])
        if not any(useful(c) for c in r[1:]):
            continue
        label = LABELS.get(clean_cell(r[4]).lower())
        if not (useful(r[1]) and area_of(r[2]) and useful(r[3]) and label and useful(r[5])):
            probs.append("finding %s: a finding, one of the five areas, what you checked, a label and evidence" % n)
            continue
        if label == "confirmed" and not (names_code_file(r[5]) or re.search(r"\bT\d{1,2}\b", r[5])):
            probs.append("finding %s is confirmed: its evidence names a file in code/ or a test case (T1...)" % n)
            continue
        good += 1
        if label == "confirmed":
            confirmed.add(n)
    measured["findings"] = good
    measured["findings_confirmed"] = len(confirmed)
    if good < MIN_FINDINGS:
        probs.insert(0, "%d complete findings, %d needed" % (good, MIN_FINDINGS))
    res.add("L9", "FAIL" if probs else "PASS", "section 6.2: " + "; ".join(probs[:3]) if probs
            else "%d findings, %d confirmed" % (good, len(confirmed)))
    return confirmed


def check_fixes(res, measured, sec, confirmed):
    probs, fixed, numbers = [], 0, []
    for key in ("6.3", "6.4"):
        body = strip_comments(sec.get(key, "")).replace(DIFF_PROMPT, " ")
        m = re.search(r"Finding:\**\s*\**\s*#?\s*(\d{1,2})\b", body)
        bl = blocks(sec.get(key, ""))
        diff = bl[0] if bl else ""
        not_feasible = re.search(r"not feasible", body, re.I)
        if not m:
            if not_feasible and word_count(body.split("not feasible", 1)[-1]) >= NO_EXPORT_MIN:
                numbers.append(None)
                continue
            probs.append("%s: the finding number (**Finding:** #1), or not feasible and why (15+ words)" % key)
            continue
        n = m.group(1)
        numbers.append(n)
        if n not in confirmed:
            probs.append("%s: finding %s is not a confirmed finding in 6.2" % (key, n))
        what = body.split("and why:", 1)[1].split("The diff", 1)[0] if "and why:" in body else ""
        if is_diff(diff):
            fixed += 1
            if word_count(what) < 10:
                probs.append("%s: what you changed and why (10+ words)" % key)
            if len(bl) < 2 or not real_block(bl[1]) or len(norm(bl[1]).split()) < 3:
                probs.append("%s: the re-test" % key)
        elif not (re.search(r"not feasible", diff + what, re.I) and word_count(diff + " " + what) >= NO_EXPORT_MIN):
            probs.append("%s: the diff, or not feasible and why (15+ words)" % key)
    if len([n for n in numbers if n]) == 2 and numbers[0] == numbers[1]:
        probs.append("two different findings")
    measured["fixes"] = fixed
    res.add("L10", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "%d fix(es) with diffs and re-tests" % fixed + ("" if fixed == 2 else ", the rest not feasible with a reason"))


def check_security(res, sec):
    probs = []
    rows = keyed(sec.get("7.1", ""))
    thin = [p for p in ("assets", "trust boundaries", "attack surfaces", "likely misuse")
            if not (row_for(rows, p) and len(row_for(rows, p)) > 1 and useful(row_for(rows, p)[1]) and words_in(row_for(rows, p)[1]) >= 4)]
    if thin:
        probs.append("7.1: 4+ words for " + ", ".join(thin))
    rows = keyed(sec.get("7.2", ""))
    bad = []
    for area in ("input / output", "injection", "permissions", "public sharing", "secrets"):
        r = row_for(rows, area)
        if not r or len(r) < 4 or not useful(r[1]) or clean_cell(r[2]).lower() not in RESULTS or not useful(r[3]):
            bad.append(area)
    if bad:
        probs.append("7.2: what you inspected, ok / issue / n/a, and the evidence for " + ", ".join(bad))
    res.add("L11", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "threat model and five areas inspected")

    probs = []
    rows = keyed(sec.get("7.3", ""))
    for kind in ("sast", "dast", "sca"):
        r = row_for(rows, kind)
        if not r or len(r) < 4 or words_in(r[1]) < 5 or not useful(r[2]) or not useful(r[3]):
            probs.append("7.3: %s explained (5+ words), what you applied and the result" % kind.upper())
    n = word_count(after_marker(sec.get("7.4", "")))
    if n < AGENT_MIN:
        probs.append("7.4: agent permissions and prompt injection, %d+ words (found %d)" % (AGENT_MIN, n))
    res.add("L12", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "SAST, DAST, SCA; agent permissions reviewed")


def check_comparison(res, measured, sec):
    rows = keyed(sec.get("8.1", ""))
    bad = [p for p in ("setup", "implementation", "debugging", "testing")
           if not (row_for(rows, p) and len(row_for(rows, p)) >= 3 and as_int(row_for(rows, p)[1]) is not None
                   and as_int(row_for(rows, p)[2]) is not None)]
    res.add("L13", "FAIL" if bad else "PASS", "section 8.1: whole minutes for both versions in " + ", ".join(bad) if bad
            else "four phases timed for both")

    probs = []
    rows = keyed(sec.get("8.2", ""))
    for crit in ("test pass count", "customization", "maintainability", "security controls", "portability", "cost"):
        r = row_for(rows, crit)
        if not r or len(r) < 4 or not all(useful(c) for c in r[1:4]):
            probs.append("8.2: %s for both, with evidence" % crit)
    r = row_for(rows, "test pass count")
    total = measured.get("test_cases")
    if r and len(r) >= 3 and total:
        for side, cell, want in (("code-based", r[1], measured.get("code_pass")), ("low-code", r[2], measured.get("lowcode_pass"))):
            m = re.search(r"(\d+)\s*/\s*(\d+)", clean_cell(cell))
            if not m:
                probs.append("8.2: the %s pass count as N/M" % side)
            elif (int(m.group(1)), int(m.group(2))) != (want, total):
                probs.append("8.2: %s says %s/%s, section 5 counts %d/%d" % (side, m.group(1), m.group(2), want, total))
    body = strip_comments(sec.get("8.3", ""))
    m = re.search(r"Selected:\**\s*\**\s*(code[- ]based|low[- ]code|no[- ]code)\b(?!\s*/)", body, re.I)
    measured["selected"] = SELECTED.get(m.group(1).lower()) if m else None
    if not m:
        probs.append("8.3: one answer after **Selected:** - code-based or low-code")
    n = word_count(after_marker(sec.get("8.3", "")))
    if n < SELECTION_MIN:
        probs.append("8.3: why, %d+ words (found %d)" % (SELECTION_MIN, n))
    res.add("L14", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "six rows with evidence, pass counts match, %s selected" % measured["selected"])


def check_decision(res, measured, sec):
    probs = []
    rows = keyed(sec.get("9.1", ""))
    thin = [p for p in ("confirmed defects", "fixes", "remaining limitations", "residual security risks")
            if not (row_for(rows, p) and len(row_for(rows, p)) > 1 and useful(row_for(rows, p)[1]))]
    if thin:
        probs.append("9.1: " + ", ".join(thin))
    body = sec.get("9.2", "")
    m = re.search(r"Decision:\**\s*\**\s*([A-Za-z ]+?)\s*(?:\*\*|$)", strip_comments(body), re.M)
    word = RELEASE.get(m.group(1).strip().lower()) if m else None
    measured["release"] = word
    if not word:
        probs.append("9.2: one decision after **Decision:** - Ready, Ready with conditions or Not ready")
    elif word == "ready" and measured.get("code_failing"):
        probs.append("9.2: Ready is not allowed while %s fail(s) on the code-based side" % ", ".join(measured["code_failing"]))
    n = word_count(after_marker(body, "Write your justification below this line"))
    if n < DECISION_MIN:
        probs.append("9.2: the justification, %d+ words (found %d)" % (DECISION_MIN, n))
    res.add("L15", "FAIL" if probs else "PASS", "section " + "; ".join(probs) if probs
            else "summary filled, %s" % word)


def check_reflection(res, measured, sec):
    body = after_marker(sec.get("10", ""), "Write your reflection below this line")
    text, _, nxt = body.partition("**Next improvement:**")
    words = word_count(text)
    measured["reflection_words"] = words
    probs = []
    if not WORDS_MIN <= words <= WORDS_MAX:
        probs.append("%d words, the task asks for %d-%d" % (words, WORDS_MIN, WORDS_MAX))
    if word_count(nxt) < 5:
        probs.append("one improvement after **Next improvement:** (5+ words)")
    res.add("L16", "FAIL" if probs else "PASS", "section 10: " + "; ".join(probs) if probs
            else "%d words, next improvement named" % words)


def check_appendix(res, measured, sec):
    complete = 0
    for key in sorted(k for k in sec if re.match(r"^11\.\d+$", k)):
        rows = keyed(sec[key])
        if rows and all(any(want in k and len(r) > 1 and useful(r[1]) for k, r in rows.items()) for want in EXCHANGE_ROWS):
            complete += 1
    measured["exchanges"] = complete
    res.add("L17", "PASS" if complete >= MIN_EXCHANGES else "FAIL", "%d complete exchanges" % complete
            if complete >= MIN_EXCHANGES else "section 11: %d complete exchanges (all seven rows), %d needed" % (complete, MIN_EXCHANGES))


# --------------------------------------------------------------------------- main


def run():
    res, measured = Results(), {}
    check_folders(res, measured)
    text = read(REPORT)
    if text is None:
        for cid in ORDER:
            if cid[0] == "L":
                res.add(cid, "ERROR", "report.md not found")
    else:
        sec = sections(text)
        check_setup(res, measured, sec)
        check_requirements(res, measured, sec)
        check_code_report(res, sec)
        check_lowcode_report(res, measured, sec)
        check_suite(res, measured, sec)
        check_review(res, sec)
        confirmed = check_findings(res, measured, sec)
        check_fixes(res, measured, sec, confirmed)
        check_security(res, sec)
        check_comparison(res, measured, sec)
        check_decision(res, measured, sec)
        check_reflection(res, measured, sec)
        check_appendix(res, measured, sec)
    res.rows = sorted(res.rows, key=lambda r: ORDER.index(r["id"]))
    return res, measured


def print_human(res, measured):
    counts = res.counts()
    print("SIS #06 - code-based vs low-code: agentic review and security\n")
    width = max(len(r["title"]) for r in res.rows)
    for r in res.rows:
        print(("%-6s %-4s %-*s  %s" % (r["verdict"], r["id"], width, r["title"], r["message"])).rstrip())
    print("-" * 78)
    print("SUMMARY pass=%d fail=%d error=%d   (%d checks)"
          % (counts["PASS"], counts["FAIL"], counts["ERROR"], len(res.rows)))
    if counts["FAIL"] or counts["ERROR"]:
        print("Every FAIL or ERROR you keep goes in report.md section 11.3 and in submission.yml known_fails.")
        print("One you report and explain costs you nothing. One you hide costs the whole criterion.")
    else:
        print("Files and shape are clean. Whether your tests, findings and decision are right is the grader's reading, not this.")


def main():
    parser = argparse.ArgumentParser(description="SIS #06 checker - run from inside sis-06/")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if not os.path.isdir("tests") and not os.path.exists(REPORT) and not os.path.isdir(CODE):
        message = "run this from inside your sis-06/ folder:  cd sis-06 && python tests/check_sis.py"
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
