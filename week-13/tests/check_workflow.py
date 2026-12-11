#!/usr/bin/env python3
"""
check_workflow.py - the Week 13 checker. DO NOT EDIT: the grader runs its own copy over your files.

    python tests/check_workflow.py          # from inside week-13/
    python tests/check_workflow.py --json   # machine-readable, for the grading pipeline

What it checks (21 checks):

    A1-A4    app/: the regression test for 121 minutes; README.md with setup and tests; .gitignore with
             .env and a generated folder; app/ clean
    E1-E3    evidence/: the issues, the 121-minute message before and after, the PR conversation
    D1       evidence/fix.diff: the change as a diff, app/ only, focused, with the regression test
    L1-L13   lab-report.md: setup, the baseline, the issues, the branch, C1-C7 before and after, the
             pull request, the review received and given, the AI review, the agent task, the merge
             gate, the evidence trace, the reflection

It never runs your code, never opens GitHub and never talks to an assistant. It reads files, in any
language. The grader opens your pull requests. A clean run is the floor, not the grade.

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

APP = "app"
EVIDENCE = "evidence"
REPORT = "lab-report.md"
DIFF = os.path.join(EVIDENCE, "fix.diff")

MAX_APP_MB = 10
MIN_IMAGE_BYTES = 3000
MAX_DIFF_FILES = 6
WORDS_MIN, WORDS_MAX = 80, 150
ANSWER_MIN, FINDINGS_MIN, COMMENTS_MIN, JUSTIFY_MIN = 50, 3, 2, 5

REASON_CODES = ("invalid_time", "past_time", "too_long", "room_blocked", "overlap", "available")
# README section 3.4: the expected reason code of each case (C7: the bookings unchanged).
EXPECTED = {"C1": "invalid_time", "C2": "available", "C3": "too_long", "C4": "overlap",
            "C5": "room_blocked", "C6": "available", "C7": "unchanged"}

AGENT_PROMPT = ("Draft a bounded background-agent task for a 121-minute validation test. Use an isolated feature "
                "branch and fictional test data only. Allow only repository inspection, focused edits and local "
                "tests. Return a diff, test output and a reviewable PR description. Require human approval before "
                "merge; do not deploy.")

IGNORED_DIRS = (".git", ".bolt", ".vscode", ".idea", "__pycache__", "node_modules", "dist", "build", "coverage",
                "venv", ".venv", "env", "target", ".gradle", ".pytest_cache", ".mypy_cache")
IGNORED_FILES = (".gitkeep", ".DS_Store")
CODE_EXT = (".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".go", ".rs", ".cs", ".cpp", ".cc",
            ".c", ".h", ".hpp", ".rb", ".php", ".swift", ".dart", ".vue", ".svelte", ".html")
TEST_NAME = re.compile(r"(^test_.*|.*_test\.\w+|.*\.(test|spec)\.\w+|.*Tests?\.\w+|^tests?\.\w+)$")
SECRET_LITERALS = re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}|\bAIza[0-9A-Za-z_-]{30,}|\bgh[pousr]_[A-Za-z0-9]{30,}|"
                             r"\bAKIA[0-9A-Z]{16}\b|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bxox[baprs]-[A-Za-z0-9-]{20,}")
SETUP_CMD = re.compile(r"\b(?:npm (?:install|ci|i)\b|pnpm install|yarn(?: install)?\b|bun install|pip3? install|"
                       r"python3? -m (?:venv|pip)|uv (?:sync|venv)|poetry install|go mod|mvn (?:install|compile)|"
                       r"gradle (?:build|assemble)|dotnet (?:restore|build)|cargo build|no dependencies|nothing to install)",
                       re.I)
TEST_CMD = re.compile(r"\b(?:(?:npm|pnpm|yarn|bun) (?:run )?test|npx vitest|vitest run|npx jest|pytest|"
                      r"python3? -m (?:unittest|pytest)|node --test|go test|mvn test|gradle test|dotnet test|cargo test)\b",
                      re.I)
ENV_LINE = re.compile(r"^/?(?:\*\*/)?\.env(?:\*|\.\*)?/?$|^\*\.env$")
GENERATED = re.compile(r"node_modules|\bdist\b|\bbuild\b|\.?venv\b|__pycache__|\bcoverage\b|\btarget\b|\*\.py[co]|"
                       r"\.next\b|\bout\b|\.pytest_cache|\bbin\b|\bobj\b")

STARTS = ("week-12", "week-11", "new")
GITHUB_USER = re.compile(r"^@?([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))$")
PR_URL = re.compile(r"https?://github\.com/([A-Za-z0-9-]+)/([\w.-]+)/pull/(\d+)", re.I)
SHA = re.compile(r"\b[0-9a-f]{7,40}\b")
ISSUE_NO = re.compile(r"#(\d+)\b")
VERDICTS = {"pass": "PASS", "fail": "FAIL", "not run": "NOT RUN", "not-run": "NOT RUN"}
REVIEWERS = {"security": "security", "performance": "performance", "tests": "tests", "test": "tests",
             "testing": "tests"}
SEVERITIES = ("high", "medium", "low")
LABELS = {"confirmed": "confirmed", "unverified": "unverified", "plausible": "unverified", "unsupported": "unsupported"}
DECISIONS = {"approve": "approve", "approved": "approve", "request changes": "request changes",
             "changes requested": "request changes", "reject": "reject", "rejected": "reject"}
GATES = ("issue is clear", "diff is focused", "required tests", "reviewer questions", "human reviewer")
SPEC_ROWS = ("goal", "allowed files", "allowed commands", "runtime limit", "sandbox", "forbidden", "must return",
             "human approval", "rollback")

TITLES = {
    "A1": "app/: a test for 121 that checks too_long and a message naming 120",
    "A2": "app/README.md: how to set it up and the test command",
    "A3": "app/.gitignore: .env and a generated folder",
    "A4": "app/ is clean: no .env, dependencies, nested .git or keys; under %d MB" % MAX_APP_MB,
    "E1": "evidence/: a real screenshot of the issues (issues.png)",
    "E2": "evidence/: the 121-minute message before and after (before, after)",
    "E3": "evidence/: a real screenshot of the PR conversation (pr-...)",
    "D1": "evidence/fix.diff: app/ only, at most %d files, a test line with 121, no key" % MAX_DIFF_FILES,
    "L1": "report 1: starting point, baseline commit, stack, test command, three usernames, AI chat",
    "L2": "report 2: README and .gitignore recorded, .env verified ignored, the baseline tests run",
    "L3": "report 3: two issues, complete, numbered and linked",
    "L4": "report 4: the branch, commits referencing an issue, files in app/, the message before and after",
    "L5": "report 5: C1-C7 before and after, reason codes unchanged, C3's message new, the suite run",
    "L6": "report 6: the PR into week-13 in your repo, four headings, both issues linked",
    "L7": "report 7.1: the review received: a classmate, %d+ comments answered, a justified decision" % COMMENTS_MIN,
    "L8": "report 7.2: the review given: a classmate's PR, %d+ comments, a justified decision" % COMMENTS_MIN,
    "L9": "report 8: the AI review read-only, three reviewers, %d+ findings classified" % FINDINGS_MIN,
    "L10": "report 9.1-9.2: the deck's agent-task prompt as sent, the nine-row task",
    "L11": "report 9.3: five gates, the decision consistent with them, the history",
    "L12": "report 9.4: the evidence trace, consistent with sections 3-7",
    "L13": "report 10: the reflection, %d-%d words, naming an issue, a case or a comment" % (WORDS_MIN, WORDS_MAX),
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


# --------------------------------------------------------------------------- lab-report.md parsing

# The answers after **Decision:** and in the "Met" column are read on their own.
PLACEHOLDER = re.compile(r"\(paste here\)|\(write here[^)]*\)|^<.*>$|^\s*#\?\s*$", re.I)


def sections(text):
    """{'1': body, '9.1': body, ...} - split on the numbered '## N.' and '### N.M' headings."""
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


def clean_cell(cell):
    return re.sub(r"<!--.*?-->", "", cell or "").strip().strip("*`").strip()


def keyed(body):
    """{first cell, lower case: row} for a table keyed by its first column."""
    return {clean_cell(r[0]).lower(): r for r in table_rows(body) if r}


def row_for(rows, key):
    return next((v for k, v in rows.items() if k.startswith(key)), None)


def useful(cell):
    cell = clean_cell(cell)
    return bool(cell) and not PLACEHOLDER.search(cell)


def filled(rows, key, cols):
    """True when the row starting with `key` has useful cells in every column of `cols`."""
    r = row_for(rows, key)
    return bool(r) and len(r) > max(cols) and all(useful(r[c]) for c in cols)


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
    m = re.match(r"^\s*(\d+)\s*(?:min(?:utes?)?)?\s*$", clean_cell(cell), re.I)
    return int(m.group(1)) if m else None


def real_block(text, lines=1):
    text = (text or "").strip()
    return bool(text) and not PLACEHOLDER.search(text) and len([l for l in text.splitlines() if l.strip()]) >= lines


def verdict_of(cell):
    return VERDICTS.get(clean_cell(cell).lower())


def names_app_file(cell):
    """True when the cell names a file that exists in app/ (src/booking.ts, booking.ts:14, ./ui.js)."""
    names = set(os.path.relpath(p, APP).replace(os.sep, "/") for p in walk_files(APP))
    bases = set(os.path.basename(n) for n in names)
    for tok in re.findall(r"[\w./-]+\.[A-Za-z0-9]{1,5}\b", clean_cell(cell)):
        tok = tok.lstrip("./")
        if tok.startswith("app/"):
            tok = tok[4:]
        if tok in names or os.path.basename(tok) in bases or any(n.endswith("/" + tok) for n in names):
            return True
    return False


def prompt_sent(block, prompt, slot=None):
    """True when the block holds the deck's prompt unchanged; `slot` ([environment]) must be filled in."""
    have = norm(block).lower()
    if slot:
        if slot in have:
            return False
        head, tail = norm(prompt).lower().split(slot)
        i = have.find(head)
        return i >= 0 and have.find(tail, i + len(head) + 2) >= 0
    return norm(prompt).lower() in have



def find_top(name):
    """app/<name>, or app/<one folder>/<name> for a project one folder deep."""
    direct = os.path.join(APP, name)
    if os.path.isfile(direct):
        return direct
    if os.path.isdir(APP):
        for d in sorted(os.listdir(APP)):
            p = os.path.join(APP, d, name)
            if d not in IGNORED_DIRS and os.path.isfile(p):
                return p
    return None


def regression_test(text):
    """True when a test for 121 checks too_long and a message naming 120 within a few lines of it."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if re.search(r"(?<![\d.])121(?![\d.])", line):
            near = "\n".join(lines[max(0, i - 3):i + 9])
            if "too_long" in near and re.search(r"""['"`][^'"`\n]*(?<![\d.])120(?![\d.])[^'"`\n]*['"`]""", near):
                return True
    return False


def code_in(cell):
    """The first reason code in a cell, by position (C7: unchanged / changed)."""
    text = clean_cell(cell).lower()
    best = None
    for c in REASON_CODES + ("unchanged",):
        m = re.search(r"(?<![\w-])%s(?![\w-])" % c, text)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), c)
    if best:
        return best[1]
    return "changed" if re.search(r"\bchanged\b", text) else None


def user(cell):
    m = GITHUB_USER.match(clean_cell(cell))
    return m.group(1).lower() if m else None


def issue_numbers(cell):
    return [int(n) for n in ISSUE_NO.findall(clean_cell(cell))]


def decision_in(body):
    m = re.search(r"Decision:\**\s*\**\s*(approved?|request changes|changes requested|rejected|reject)\b(?!\s*/)",
                  strip_comments(body or ""), re.I)
    return DECISIONS.get(m.group(1).lower()) if m else None


def comment_rows(body, first):
    """Rows of a comment table with a substantive comment (5+ words) and the other columns filled."""
    out = []
    for r in table_rows(body):
        if len(r) < 4 or clean_cell(r[1]).lower() == first or not useful(r[1]):
            continue
        if words_in(r[1]) >= 5 and not re.match(r"^\s*(lgtm|looks good|ok|nice|good job)\W*$", clean_cell(r[1]), re.I) \
                and useful(r[2]) and useful(r[3]):
            out.append(r)
    return out


# --------------------------------------------------------------------------- A, E, D: the folders


def check_folders(res, measured):
    files = list(walk_files(APP))
    measured["app_files"] = len(files)
    source = [p for p in files if p.lower().endswith(CODE_EXT) and os.path.getsize(p) < 2 * 1024 * 1024]
    tests = [p for p in source if TEST_NAME.match(os.path.basename(p))
             or "/tests/" in "/" + rel(p) or "/__tests__/" in "/" + rel(p)]
    regress = [p for p in tests if regression_test(read(p) or "")]
    if not files:
        res.add("A1", "ERROR", "app/ is empty or missing - bring your project over in Part 0")
    elif not source:
        res.add("A1", "FAIL", "app/ holds no source files")
    elif not tests:
        res.add("A1", "FAIL", "no test file in app/ (name it like booking.test.ts or test_booking.py)")
    elif not regress:
        res.add("A1", "FAIL", "no test for 121 checks too_long and a message naming 120 - Issue #2's test (Part 4)")
    else:
        res.add("A1", "PASS", "%d source files; the regression test is in %s" % (len(source), rel(regress[0])))

    readme = find_top("README.md") or find_top("readme.md") or find_top("README")
    if not files:
        res.add("A2", "ERROR", "nothing to check until app/ holds the project")
    elif not readme:
        res.add("A2", "FAIL", "no app/README.md - setup and test instructions (Part 1)")
    else:
        text = read(readme) or ""
        lack = [n for n, rx in (("a setup command (or: no dependencies)", SETUP_CMD), ("the test command", TEST_CMD))
                if not rx.search(text)]
        res.add("A2", "FAIL" if lack else "PASS", "%s needs %s" % (rel(readme), " and ".join(lack)) if lack
                else "%s: setup and tests" % rel(readme))

    ignore = find_top(".gitignore")
    if not files:
        res.add("A3", "ERROR", "nothing to check until app/ holds the project")
    elif not ignore:
        res.add("A3", "FAIL", "no app/.gitignore (Part 1)")
    else:
        lines = [l.strip() for l in (read(ignore) or "").splitlines() if l.strip() and not l.strip().startswith("#")]
        lack = []
        if not any(ENV_LINE.match(l) for l in lines):
            lack.append("a line that ignores .env")
        if not any(GENERATED.search(l) for l in lines):
            lack.append("a generated folder (node_modules/, dist/, .venv/, __pycache__/ ...)")
        res.add("A3", "FAIL" if lack else "PASS", "%s needs %s" % (rel(ignore), " and ".join(lack)) if lack
                else "%s: .env and generated files" % rel(ignore))

    probs, size = [], 0
    if os.path.isdir(APP):
        for here, dirs, names in os.walk(APP):
            for d in list(dirs):
                if d in ("node_modules", "venv", ".venv", ".git", "target", ".gradle"):
                    probs.append("%s/%s must not be committed" % (rel(here), d))
                    dirs.remove(d)
                elif d in IGNORED_DIRS:
                    dirs.remove(d)
            for n in names:
                p = os.path.join(here, n)
                if n == ".env" or (n.startswith(".env.") and n not in (".env.example", ".env.sample")):
                    probs.append("%s must not be committed" % rel(p))
                try:
                    size += os.path.getsize(p)
                    if os.path.getsize(p) < 2 * 1024 * 1024 and SECRET_LITERALS.search(read(p) or ""):
                        probs.append("a key-like string in %s" % rel(p))
                except OSError:
                    pass
    if size > MAX_APP_MB * 1024 * 1024:
        probs.append("app/ is %.1f MB - source, config and docs only" % (size / 1048576.0))
    if not files:
        res.add("A4", "ERROR", "nothing to check until app/ holds the project")
    else:
        res.add("A4", "FAIL" if probs else "PASS", "; ".join(probs[:4]) if probs else "clean")

    def shots(pattern):
        if not os.path.isdir(EVIDENCE):
            return [], []
        found = [os.path.join(EVIDENCE, n) for n in sorted(os.listdir(EVIDENCE))
                 if re.match(pattern, n, re.I) and n.lower().endswith((".png", ".jpg", ".jpeg"))]
        return found, [p for p in found if os.path.getsize(p) >= MIN_IMAGE_BYTES and image_info(p)]

    for cid, pattern, name in (("E1", r"^issues\.", "evidence/issues.png"), ("E3", r"^pr[-_]", "evidence/pr-....png")):
        found, good = shots(pattern)
        if good:
            res.add(cid, "PASS", rel(good[0]) + (" (+%d more)" % (len(good) - 1) if len(good) > 1 else ""))
        else:
            res.add(cid, "FAIL", "%s is not a real PNG or JPEG screenshot" % rel(found[0]) if found else "no " + name)
    lack = []
    for which in ("before", "after"):
        found, good = shots(r"^%s\." % which)
        if not good:
            lack.append("%s is not a real screenshot" % rel(found[0]) if found else "no evidence/%s.png" % which)
    res.add("E2", "FAIL" if lack else "PASS", "; ".join(lack) if lack else "before and after")

    check_diff(res, measured)


def check_diff(res, measured):
    text = read(DIFF)
    if text is None:
        res.add("D1", "FAIL", "no evidence/fix.diff - git diff <baseline> fix/duration-feedback -- week-13/app (Part 5)")
        return
    files, outside, test_121, keys, current = [], [], False, False, None
    for line in text.splitlines():
        m = re.match(r"^diff --git a/(\S+) b/(\S+)", line)
        if m:
            current = m.group(2)
            files.append(current)
            if not re.match(r"^(?:[\w.-]+/)?app/", current):
                outside.append(current)
            continue
        if line.startswith("+") and not line.startswith("+++"):
            if SECRET_LITERALS.search(line):
                keys = True
            if current and TEST_NAME.match(os.path.basename(current)) and re.search(r"(?<![\d.])121(?![\d.])", line):
                test_121 = True
    measured["diff_files"] = len(files)
    probs = []
    if not files:
        probs.append("not a git diff: no 'diff --git' line")
    else:
        if outside:
            probs.append("it touches %s, outside app/ - the fix branch changes app/ only" % ", ".join(outside[:2]))
        if len(files) > MAX_DIFF_FILES:
            probs.append("%d files changed, at most %d: keep the change focused" % (len(files), MAX_DIFF_FILES))
        if not test_121:
            probs.append("no added line with 121 in a test file - the regression test of Issue #2")
        if keys:
            probs.append("a key-like string in an added line")
    res.add("D1", "FAIL" if probs else "PASS", "; ".join(probs) if probs
            else "%d file(s) in app/, the regression test added" % len(files))


# --------------------------------------------------------------------------- L: the report


def check_setup(res, measured, sec):
    rows = keyed(sec.get("1", ""))
    need = (("starting point", "the starting point"), ("baseline commit", "the baseline commit"),
            ("stack", "the stack"), ("test command", "the test command"), ("my github", "your GitHub username"),
            ("my reviewer", "your reviewer's username"), ("the classmate whose pr", "whose PR you review"),
            ("ai chat", "the AI chat"), ("its exact model", "the exact model"))
    lacking = [say for key, say in need if not filled(rows, key, (1,))]
    start = clean_cell(row_for(rows, "starting point")[1]).lower() if filled(rows, "starting point", (1,)) else ""
    measured["starting_point"] = start if start in STARTS else None
    if start and start not in STARTS:
        lacking.append("the starting point as " + ", ".join(STARTS))
    base = clean_cell(row_for(rows, "baseline commit")[1]) if filled(rows, "baseline commit", (1,)) else ""
    m = SHA.search(base)
    measured["baseline_commit"] = m.group(0) if m else None
    if base and not m:
        lacking.append("the baseline commit as a hash")
    names = {}
    for key, say in (("my github", "your GitHub username"), ("my reviewer", "your reviewer's username"),
                     ("the classmate whose pr", "the classmate's username")):
        if filled(rows, key, (1,)):
            names[key] = user(row_for(rows, key)[1])
            if not names[key]:
                lacking.append(say + " as a GitHub username (letters, digits, hyphens)")
    me, reviewer = names.get("my github"), names.get("my reviewer")
    measured["github"], measured["reviewer"], measured["reviewee"] = me, reviewer, names.get("the classmate whose pr")
    if me and (reviewer == me or measured["reviewee"] == me):
        lacking.append("a classmate, not yourself, as reviewer and as the author you review")
    res.add("L1", "FAIL" if lacking else "PASS", "section 1 needs: " + ", ".join(lacking) if lacking
            else "setup recorded, reviewed by %s" % reviewer)


def check_baseline(res, sec):
    probs = []
    rows = keyed(sec.get("2.1", ""))
    for key, say in (("setup command", "the setup command"), ("test command", "the test command"),
                     ("what `app/.gitignore`", "what .gitignore excludes")):
        if not filled(rows, key.replace("`", ""), (1,)) and not filled(rows, key, (1,)):
            probs.append(say)
    b = blocks(sec.get("2.1", ""))
    out = b[0] if b else ""
    if not real_block(out):
        probs.append("2.1: the output of git check-ignore -v")
    elif not re.search(r"\.gitignore:\d+:\S*\.env", out) and not re.search(r"\.gitignore:\d+:.*\s\S*\.env\b", out):
        probs.append("2.1: check-ignore shows no .gitignore line ignoring .env - it is not ignored")
    b = blocks(sec.get("2.2", ""))
    if not real_block(b[0] if b else "", 3):
        probs.append("2.2: the baseline test command and its real output (3+ lines)")
    res.add("L2", "FAIL" if probs else "PASS", "section 2 needs: " + ", ".join(probs) if probs
            else ".env verified ignored, the baseline tests run")


def check_issues(res, measured, sec):
    rows = keyed(sec.get("3.1", ""))
    probs = []
    keys = ("github number", "title", "current behaviour", "expected behaviour", "acceptance criteria",
            "owner", "labels", "status", "linked to")
    thin = [k for k in keys if not filled(rows, k, (1, 2))]
    if thin:
        probs.append("3.1: both issues need " + ", ".join(thin))
    nums = []
    if filled(rows, "github number", (1, 2)):
        r = row_for(rows, "github number")
        nums = [issue_numbers(r[1]), issue_numbers(r[2])]
        if not all(len(n) == 1 for n in nums):
            probs.append("3.1: each GitHub number as #N")
            nums = []
        else:
            nums = [nums[0][0], nums[1][0]]
            if nums[0] == nums[1]:
                probs.append("3.1: two different issues")
    measured["issues"] = nums
    for k in ("acceptance criteria", "current behaviour", "expected behaviour"):
        r = row_for(rows, k)
        if r and len(r) > 2 and any(useful(c) and words_in(c) < 4 for c in r[1:3]):
            probs.append("3.1: %s in 4+ words for each issue" % k)
    r = row_for(rows, "linked to")
    if nums and r and len(r) > 2:
        if nums[0] not in issue_numbers(r[2]) and nums[1] not in issue_numbers(r[1]):
            probs.append("3.1: link the issues: #%d in Issue #2's row, or #%d in Issue #1's" % (nums[0], nums[1]))
    if word_count(after_marker(sec.get("3.2", ""))) < 4:
        probs.append("3.2: what issues.png shows")
    res.add("L3", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "issues #%d and #%d, complete and linked" % tuple(nums))


def check_branch(res, measured, sec):
    probs = []
    rows = keyed(sec.get("4.1", ""))
    branch = clean_cell(row_for(rows, "branch name")[1]) if filled(rows, "branch name", (1,)) else ""
    measured["branch"] = branch or None
    if not branch:
        probs.append("4.1: the branch name")
    elif branch.lower() in ("main", "master", "week-13") or not re.match(r"^[\w./-]+$", branch):
        probs.append("4.1: a feature branch such as fix/duration-feedback, not %s" % branch)
    if not filled(rows, "created from", (1,)) or "week-13" not in row_for(rows, "created from")[1].lower():
        probs.append("4.1: created from week-13")
    issues = set(measured.get("issues") or [])
    commits = [r for r in table_rows(sec.get("4.2", "")) if len(r) >= 3 and SHA.search(clean_cell(r[0]))
               and useful(r[1])]
    measured["commits"] = [SHA.search(clean_cell(r[0])).group(0) for r in commits]
    if not commits:
        probs.append("4.2: the branch's commits, hash and message")
    elif issues and not any(set(issue_numbers(r[1])) & issues for r in commits):
        probs.append("4.2: no commit message references #%s" % " or #".join(str(n) for n in sorted(issues)))
    changed = [r for r in table_rows(sec.get("4.3", "")) if len(r) >= 3 and useful(r[0])
               and not clean_cell(r[0]).lower().startswith("file in")]
    if not changed:
        probs.append("4.3: the changed files")
    else:
        wrong = [clean_cell(r[0])[:40] for r in changed if not names_app_file(r[0])]
        if wrong:
            probs.append("4.3: \"%s\" is not a file in app/" % wrong[0])
    rows = keyed(sec.get("4.4", ""))
    if not (filled(rows, "before", (1,)) and filled(rows, "after", (1,))):
        probs.append("4.4: the message before and after")
    else:
        before, after = norm(clean_cell(row_for(rows, "before")[1])), norm(clean_cell(row_for(rows, "after")[1]))
        if before.lower() == after.lower():
            probs.append("4.4: the message did not change")
        elif not re.search(r"(?<!\d)120(?!\d)", after):
            probs.append("4.4: the new message must say the limit, 120 minutes (README 3.3)")
        elif not re.search(r"(?<!\d)121(?!\d)", after):
            probs.append("4.4: the new message must say what was entered, 121 (README 3.3)")
    res.add("L4", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "%s, %d commit(s), %d file(s), the message says the limit" % (branch, len(commits), len(changed)))


def check_cases(res, measured, sec):
    seen, probs = {}, []
    for r in table_rows(sec.get("5.1", "")):
        cid = clean_cell(r[0]).upper() if r else ""
        if len(r) < 6 or cid not in EXPECTED or not any(useful(c) for c in r[1:]):
            continue
        v = verdict_of(r[5])
        miss = [n for n, ok in (("input", useful(r[1])), ("expected", useful(r[2])), ("before", useful(r[3])),
                                ("after", useful(r[4])), ("verdict", v)) if not ok]
        if miss:
            probs.append("%s: %s" % (cid, ", ".join(miss)))
            continue
        want = EXPECTED[cid]
        if code_in(r[2]) != want:
            probs.append("%s: the expected result is `%s` (README 3.4)" % (cid, want))
        before, after = code_in(r[3]), code_in(r[4])
        if v != "NOT RUN":
            if not before or not after:
                probs.append("%s: start each observed cell with the reason code" % cid)
            elif before != after and not (cid == "C7" and v == "FAIL"):
                probs.append("%s: the reason code changed (%s -> %s): booking decisions must not change" % (cid, before, after))
            if v == "PASS" and after and after != want:
                probs.append("%s: PASS, but the branch returned %s" % (cid, after))
            if v == "PASS" and cid == "C3" and (norm(clean_cell(r[3])).lower() == norm(clean_cell(r[4])).lower()
                                                or not re.search(r"(?<!\d)120(?!\d)", clean_cell(r[4]))):
                probs.append("C3: PASS needs the new message, naming 120, after the change")
        seen[cid] = v
    lack = [c for c in EXPECTED if c not in seen]
    measured["cases"] = len(seen)
    measured["cases_pass"] = sum(1 for v in seen.values() if v == "PASS")
    if lack and not [p for p in probs if p[:2] in lack]:
        probs.insert(0, "no complete row for " + ", ".join(lack))
    if word_count(after_marker(sec.get("5.2", "").split("```")[0])) < 3:
        probs.append("5.2: the regression test's file and name")
    b = blocks(sec.get("5.2", ""))
    if not real_block(b[0] if b else "", 3):
        probs.append("5.2: the suite's real output on the branch (3+ lines)")
    if word_count(after_marker(sec.get("5.3", ""))) < 4:
        probs.append("5.3: what before.png and after.png show")
    res.add("L5", "FAIL" if probs else "PASS", "section 5: " + "; ".join(probs[:3]) +
            (" (+%d more)" % (len(probs) - 3) if len(probs) > 3 else "") if probs
            else "C1-C7 before and after, codes unchanged, %d/7 PASS" % measured["cases_pass"])


def check_pr(res, measured, sec):
    probs = []
    rows = keyed(sec.get("6", ""))
    r = row_for(rows, "pull request url")
    m = PR_URL.search(r[1]) if r and len(r) > 1 else None
    measured["pull_request"] = int(m.group(3)) if m else None
    if not m:
        probs.append("the pull request URL (https://github.com/<you>/<repo>/pull/N)")
    elif measured.get("github") and m.group(1).lower() != measured["github"]:
        probs.append("the PR is in %s's repository, not yours (%s)" % (m.group(1), measured["github"]))
    r = row_for(rows, "base")
    base = clean_cell(r[1]).lower() if r and len(r) > 1 else ""
    if not re.search(r"\bweek-13\b", base):
        probs.append("base week-13 (not main)")
    elif re.search(r"\bmain\b", base.split("<")[0]):
        probs.append("the base is week-13, not main")
    if measured.get("branch") and measured["branch"].lower() not in base:
        probs.append("compare: the branch of 4.1, %s" % measured["branch"])
    if not filled(rows, "title", (1,)):
        probs.append("the title")
    issues = measured.get("issues") or []
    r = row_for(rows, "issues linked")
    if issues and (not r or len(r) < 2 or not set(issues) <= set(issue_numbers(r[1]))):
        probs.append("both issues linked (#%s)" % " and #".join(map(str, issues)))
    b = blocks(sec.get("6", ""))
    desc = b[0] if b else ""
    if not real_block(desc, 3):
        probs.append("the description, pasted")
    else:
        lack = [h for h in ("problem", "changed files", "test evidence", "risks") if h not in desc.lower()]
        if lack:
            probs.append("the description's headings: " + ", ".join(lack))
        if issues and not set(issues) <= set(int(n) for n in ISSUE_NO.findall(desc)):
            probs.append("the description names both issues")
    res.add("L6", "FAIL" if probs else "PASS", "section 6 needs: " + "; ".join(probs[:3]) if probs
            else "PR #%d into week-13, four headings, both issues" % measured["pull_request"])


def check_review_received(res, measured, sec):
    probs = []
    body = sec.get("7.1", "")
    rows = keyed(body)
    who = user(row_for(rows, "reviewer")[1]) if filled(rows, "reviewer", (1,)) else None
    measured["reviewed_by"] = who
    if not who:
        probs.append("the reviewer's GitHub username")
    elif who == measured.get("github"):
        probs.append("a classmate, not you: nobody approves their own PR")
    elif measured.get("reviewer") and who != measured["reviewer"]:
        probs.append("the reviewer is %s here and %s in section 1" % (who, measured["reviewer"]))
    n = len(comment_rows(body, "the reviewer's comment"))
    if n < COMMENTS_MIN:
        probs.append("%d+ substantive comments (5+ words) with your answer and what changed (found %d)" % (COMMENTS_MIN, n))
    d = decision_in(body)
    measured["review_received"] = d
    if not d:
        probs.append("one answer after **Decision:** - approve, request changes or reject")
    if word_count(after_marker(body)) < JUSTIFY_MIN:
        probs.append("the reviewer's justification, %d+ words" % JUSTIFY_MIN)
    res.add("L7", "FAIL" if probs else "PASS", "section 7.1 needs: " + "; ".join(probs) if probs
            else "reviewed by %s, %d comments answered, %s" % (who, n, d))


def check_review_given(res, measured, sec):
    probs = []
    body = sec.get("7.2", "")
    rows = keyed(body)
    r = row_for(rows, "the pull request i reviewed")
    m = PR_URL.search(r[1]) if r and len(r) > 1 else None
    measured["reviewed_pr"] = m.group(0) if m else None
    if not m:
        probs.append("the URL of the PR you reviewed")
    elif measured.get("github") and m.group(1).lower() == measured["github"]:
        probs.append("a classmate's PR, in their repository, not yours")
    elif measured.get("reviewee") and m.group(1).lower() != measured["reviewee"]:
        probs.append("the PR is %s's, section 1 says you review %s" % (m.group(1), measured["reviewee"]))
    n = len(comment_rows(body, "my comment"))
    if n < COMMENTS_MIN:
        probs.append("%d+ substantive comments (5+ words) with the author's answer (found %d)" % (COMMENTS_MIN, n))
    d = decision_in(body)
    if not d:
        probs.append("one answer after **Decision:** - approve, request changes or reject")
    if word_count(after_marker(body)) < JUSTIFY_MIN:
        probs.append("your justification, %d+ words" % JUSTIFY_MIN)
    res.add("L8", "FAIL" if probs else "PASS", "section 7.2 needs: " + "; ".join(probs) if probs
            else "%s reviewed, %d comments, %s" % (m.group(1), n, d))


def check_ai_review(res, measured, sec):
    probs = []
    b = blocks(sec.get("8.1", ""))
    sent = norm(b[0] if b else "").lower()
    if not real_block(b[0] if b else ""):
        probs.append("8.1: the prompt you sent")
    else:
        if not re.search(r"read[- ]only|do not (?:rewrite|modify|change|edit)|don't (?:rewrite|modify|change|edit)", sent):
            probs.append("8.1: the prompt must say read-only")
        lack = [w for w in ("security", "performance", "test") if w not in sent]
        if lack:
            probs.append("8.1: the prompt must name the %s reviewer" % " and ".join(lack))
    if len(b) < 2 or PLACEHOLDER.search(b[1]) or len(norm(b[1]).split()) < ANSWER_MIN:
        probs.append("8.1: the answer (%d+ words)" % ANSWER_MIN)
    good, who = [], set()
    for r in table_rows(sec.get("8.2", "")):
        if len(r) < 6 or clean_cell(r[0]).lower() == "reviewer" or not any(useful(c) for c in r):
            continue
        rv, sev, lab = REVIEWERS.get(clean_cell(r[0]).lower()), clean_cell(r[3]).lower(), LABELS.get(clean_cell(r[4]).lower())
        where = clean_cell(r[2])
        line_ok = re.search(r":\d+|\bline\s*\d+|\bL\d+\b|\blines?\s*\d+", where, re.I)
        file_ok = names_app_file(where) if lab != "unsupported" else bool(re.search(r"[\w./-]+\.\w{1,5}\b", where))
        if rv and useful(r[1]) and sev in SEVERITIES and lab and file_ok and line_ok and words_in(r[5]) >= 3:
            good.append((rv, lab))
            who.add(rv)
    measured["findings"] = len(good)
    measured["findings_confirmed"] = sum(1 for _, lab in good if lab == "confirmed")
    if len(good) < FINDINGS_MIN:
        probs.append("8.2: %d+ complete findings: reviewer, finding, a file in app/ and its line, severity, "
                     "classification, what you checked in 3+ words (found %d)" % (FINDINGS_MIN, len(good)))
    elif len(who) < 3:
        probs.append("8.2: a finding from each reviewer; missing " + ", ".join(sorted({"security", "performance", "tests"} - who)))
    res.add("L9", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "read-only, three reviewers, %d findings, %d confirmed" % (len(good), measured["findings_confirmed"]))


def check_agent_task(res, measured, sec):
    probs = []
    b = blocks(sec.get("9.1", ""))
    if not prompt_sent(b[0] if b else "", AGENT_PROMPT):
        probs.append("9.1: the deck's agent-task prompt, exactly as written")
    if len(b) < 2 or PLACEHOLDER.search(b[1]) or len(norm(b[1]).split()) < ANSWER_MIN:
        probs.append("9.1: the answer (%d+ words)" % ANSWER_MIN)
    rows = keyed(sec.get("9.2", ""))
    thin = [k for k in SPEC_ROWS if not filled(rows, k, (1,))]
    if thin:
        probs.append("9.2: " + ", ".join(thin))
    else:
        cell = lambda k: clean_cell(row_for(rows, k)[1]).lower()
        if measured.get("issues") and not set(issue_numbers(cell("goal"))) & set(measured["issues"]):
            probs.append("9.2: the goal names the issue (#%d)" % measured["issues"][-1])
        if not names_app_file(cell("allowed files")):
            probs.append("9.2: allowed files as real paths in app/")
        if not re.search(r"\d", cell("runtime limit")):
            probs.append("9.2: the runtime limit as a number (minutes)")
        lack = [w for w, rx in (("secrets", r"secret|key|token|credential|\.env"), ("production", r"production|prod\b"),
                                ("deployment", r"deploy"), ("a direct merge", r"merg|push(?:ing)? to (?:main|week-13)"))
                if not re.search(rx, cell("forbidden"))]
        if lack:
            probs.append("9.2: forbidden must name " + ", ".join(lack))
        lack = [w for w, rx in (("a branch", r"branch"), ("a diff", r"diff"), ("test logs", r"test"),
                                ("a pull request", r"pull request|\bpr\b")) if not re.search(rx, cell("must return"))]
        if lack:
            probs.append("9.2: must return " + ", ".join(lack))
        if words_in(cell("rollback")) < 4:
            probs.append("9.2: how to roll back, 4+ words")
    res.add("L10", "FAIL" if probs else "PASS", "section " + "; ".join(probs[:3]) if probs
            else "the deck's prompt as sent, a bounded nine-row task")


def check_gate(res, measured, sec):
    probs = []
    body = sec.get("9.3", "")
    rows = keyed(body)
    met = {}
    for g in GATES:
        r = row_for(rows, g)
        if not r or len(r) < 3 or clean_cell(r[1]).lower() not in ("yes", "no") or not useful(r[2]):
            probs.append("gate \"%s\": yes or no, and the evidence" % g)
        else:
            met[g] = clean_cell(r[1]).lower() == "yes"
    m = re.search(r"Decision:\**\s*\**\s*(no[- ]merge|merged)\b(?!\s*/)", strip_comments(body), re.I)
    decision = ("no-merge" if m.group(1).lower().startswith("no") else "merged") if m else None
    measured["decision"] = decision
    merge_sha = None
    if not decision:
        probs.append("one answer after **Decision:** - MERGED or NO MERGE")
    elif decision == "merged":
        no = [g for g, ok in met.items() if not ok]
        if no:
            probs.append("MERGED while a gate is no (%s): the answer is NO MERGE" % no[0])
        r = row_for(rows, "merge commit")
        sm = SHA.search(clean_cell(r[1])) if r and len(r) > 1 else None
        merge_sha = sm.group(0) if sm else None
        if not merge_sha:
            probs.append("the merge commit's hash")
    else:
        r = row_for(rows, "blocker")
        if not r or len(r) < 2 or words_in(r[1]) < 5:
            probs.append("NO MERGE needs the blocker and the next step, 5+ words")
    measured["merge_commit"] = merge_sha
    b = blocks(body)
    log = b[0] if b else ""
    if not real_block(log, 3):
        probs.append("git log --oneline --graph of week-13 (3+ lines)")
    elif merge_sha and merge_sha[:7].lower() not in log.lower():
        probs.append("the merge commit %s is not in the pasted history" % merge_sha[:7])
    res.add("L11", "FAIL" if probs else "PASS", "section 9.3: " + "; ".join(probs[:3]) if probs
            else "five gates, %s, history pasted" % ("MERGED" if decision == "merged" else "NO MERGE"))


def check_trace(res, measured, sec):
    probs = []
    rows = keyed(sec.get("9.4", ""))
    keys = ("issue ids", "branch", "commit ids", "pull request", "reviewer", "test result", "final merge status")
    thin = [k for k in keys if not filled(rows, k, (1,))]
    if thin:
        probs.append(", ".join(thin))
    else:
        cell = lambda k: clean_cell(row_for(rows, k)[1])
        if measured.get("issues") and not set(measured["issues"]) <= set(issue_numbers(cell("issue ids"))):
            probs.append("issue IDs: #%s as in 3.1" % " and #".join(map(str, measured["issues"])))
        if measured.get("branch") and measured["branch"].lower() not in cell("branch").lower():
            probs.append("branch: %s as in 4.1" % measured["branch"])
        shas = [s.lower() for s in SHA.findall(cell("commit ids").lower())]
        known = [c.lower() for c in (measured.get("commits") or [])] + ([measured["merge_commit"].lower()]
                                                                          if measured.get("merge_commit") else [])
        if not shas:
            probs.append("commit IDs as hashes")
        elif known and not any(s[:7] == k[:7] for s in shas for k in known):
            probs.append("commit IDs: none of them is in 4.2 or 9.3")
        pr = measured.get("pull_request")
        if pr and not re.search(r"(?:#|/pull/)%d\b" % pr, cell("pull request")):
            probs.append("pull request: #%d as in section 6" % pr)
        if measured.get("reviewed_by") and measured["reviewed_by"] not in cell("reviewer").lower():
            probs.append("reviewer: %s as in 7.1" % measured["reviewed_by"])
        status = cell("final merge status").lower()
        said = "no-merge" if re.search(r"no[- ]merge|not merged|open", status) else ("merged" if "merged" in status else None)
        if measured.get("decision") and said != measured["decision"]:
            probs.append("final merge status: %s as in 9.3" % ("MERGED" if measured["decision"] == "merged" else "NO MERGE"))
    res.add("L12", "FAIL" if probs else "PASS", "section 9.4 needs: " + "; ".join(probs[:3]) if probs
            else "issue, branch, commits, PR, reviewer and status agree with sections 3-9")


def check_reflection(res, measured, sec):
    body = after_marker(sec.get("10", ""), "Write your reflection below this line")
    words = word_count(body)
    measured["reflection_words"] = words
    probs = []
    if not WORDS_MIN <= words <= WORDS_MAX:
        probs.append("%d words, the task asks for %d-%d" % (words, WORDS_MIN, WORDS_MAX))
    if not re.search(r"#\d+\b|\bC[1-7]\b|\bcomment", strip_comments(body), re.I):
        probs.append("name an issue (#4), a case (C3) or a review comment")
    res.add("L13", "FAIL" if probs else "PASS", "section 10: " + "; ".join(probs) if probs
            else "%d words, specific" % words)


# --------------------------------------------------------------------------- main


def run():
    res, measured = Results(), {}
    check_folders(res, measured)
    text = read(REPORT)
    if text is None:
        for cid in ORDER:
            if cid[0] == "L":
                res.add(cid, "ERROR", "lab-report.md not found")
    else:
        sec = sections(text)
        check_setup(res, measured, sec)
        check_baseline(res, sec)
        check_issues(res, measured, sec)
        check_branch(res, measured, sec)
        check_cases(res, measured, sec)
        check_pr(res, measured, sec)
        check_review_received(res, measured, sec)
        check_review_given(res, measured, sec)
        check_ai_review(res, measured, sec)
        check_agent_task(res, measured, sec)
        check_gate(res, measured, sec)
        check_trace(res, measured, sec)
        check_reflection(res, measured, sec)
    res.rows = sorted(res.rows, key=lambda r: ORDER.index(r["id"]))
    return res, measured


def print_human(res, measured):
    counts = res.counts()
    print("Week 13 - team workflow: issue, branch, review, merge gate\n")
    width = max(len(r["title"]) for r in res.rows)
    for r in res.rows:
        print(("%-6s %-4s %-*s  %s" % (r["verdict"], r["id"], width, r["title"], r["message"])).rstrip())
    print("-" * 78)
    print("SUMMARY pass=%d fail=%d error=%d   (%d checks)"
          % (counts["PASS"], counts["FAIL"], counts["ERROR"], len(res.rows)))
    if counts["FAIL"] or counts["ERROR"]:
        print("Every FAIL or ERROR you keep goes in lab-report.md section 9.5 and in submission.yml known_fails.")
        print("One you report and explain costs you nothing extra. One you hide costs the whole criterion.")
    else:
        print("Files and shape are clean. Whether the review and the merge were real is the grader's reading, on GitHub.")


def main():
    parser = argparse.ArgumentParser(description="Week 13 checker - run from inside week-13/")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if not os.path.isdir("tests") and not os.path.exists(REPORT) and not os.path.isdir(APP):
        message = "run this from inside your week-13/ folder:  cd week-13 && python tests/check_workflow.py"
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
