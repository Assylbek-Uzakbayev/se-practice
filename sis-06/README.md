# SIS #06 — Code-Based vs Low-Code: Agentic Review and Security

**Course:** AI-Driven Software Engineering (Fall 2026, KBTU SITE)
**SIS #06** · 2 points · individual · AI-use level: **D (AI-integrated, disclosure required)**
**Deadline:** Friday 11 December 2026, 23:59 (Almaty)

> **One feature, built twice.** Choose a small, non-sensitive application of your own: a task
> tracker, a student event organizer, an inventory checker, an appointment request form, or another
> suitable example. Define **one** feature with measurable acceptance criteria. Build it once in
> source code and once in a free low-code or no-code builder, with identical inputs, outputs and
> rules. Test both against the same eight cases, have an AI review the code without touching it,
> assess the security, and decide with measured evidence which approach you would keep.
>
> **Any language, any free builder.** HTML/JavaScript, Python, or an existing project of yours for the
> code-based side. For the low-code side, any builder you can use for free: Google Sheets or Forms
> with formulas, Glide, AppSheet, Softr, Airtable, Bubble, Make, n8n, or similar. **Do not buy a
> subscription.** The Smart Campus Booking app is **not required**.
>
> **Your choices, frozen once made:** the application and its feature, the code-based language, the
> low-code platform, and the assistant (record the **exact model**: "ChatGPT" is a tool, not a model;
> write `not displayed` if the tool hides it). A low-code platform's built-in AI may help you build
> the low-code version; disclose it like any other AI use.
> **The same for everyone:** the tasks and their order (§4), the file layout (§2), the eight-case
> minimum, the verdict words, and the rule that every claim needs evidence.

---

## 1. The idea

Weeks 11 and 12 asked two questions: can an AI reviewer find real defects in code you own, and when
is a visual builder the better engineering choice? This SIS answers both on the same feature, so the
comparison is between two implementations of one contract, not between two different apps.

Three rules carry the whole assignment, from the brief:

> **Use an AI assistant, but independently inspect, test and approve its output.**
> **Use only fictional or public sample data. No payments, no real student records, no production
> credentials.**
> **Never scan a system you are not authorized to test.** Your own application, on your own machine
> or your own free account, is the only target.

A real LLM-powered feature is **optional**. If you include one, give it a safe fallback, and keep any
key out of the repository and out of the browser.

"Slide N" in this README points into the assignment brief, so the grader can trace every rule to
it. You need only this README: everything the brief asks is written out here. The background is our
Lessons #11 (agentic code review) and #12 (security; no-code and low-code), posted in our Teams.

---

## 2. What you hand in

By the deadline, your branch `sis-06` must contain:

```
sis-06/
├── README.md                  # this file (read-only)
├── report.md                  # THE worksheet: fill in all 11 sections
├── AI_USAGE.md                # AI disclosure
├── submission.yml             # machine-readable declaration: facts only
├── code/                      # the code-based implementation (Task 2)
│   ├── README.md              #   how to build and run it, with the commands in a code block
│   └── <the source files>     #   validation, core logic and output kept apart
├── lowcode/                   # the low-code implementation (Task 3)
│   └── <the export files>     #   the platform's export, or a README.md saying why none exists
├── evidence/                  # screenshots: both implementations working (Tasks 2-3)
│   ├── code-<anything>.png    #   at least one of the code-based version
│   └── lowcode-<anything>.png #   at least one of the low-code version
└── tests/
    ├── check_sis.py           # provided checker: do not edit
    └── validate_submission.py # provided validator: do not edit
```

Screenshots are `.png` or `.jpg`, named `code-…` and `lowcode-…` (for example `code-demo.png`,
`lowcode-rules.png`). **Never commit** `node_modules/`, a virtual environment, a `.git` folder
inside `code/`, a `.env` file, or any real key, password, token or personal data. `code/` stays
under 10 MB.

---

## 3. Starting point (~20 min)

1. **Choose the application and ONE feature** (brief, slide 8). Small is better: "check whether an
   appointment request fits the opening hours", "add a task with a due date and reject past dates",
   "reserve 1–4 seats for an event". The same inputs, outputs and rules must be possible in a free
   builder, so check the builder can do it before you commit to the feature.
2. Branch and folder:
   ```text
   git checkout main && git pull && git checkout -b sis-06
   # unzip SIS_06.zip into the root of your se-practice repository, so sis-06/README.md exists
   ```
3. **Preserve the starting version** (brief: "preserve the starting version or screenshot"):
   - **Adapting an existing project:** copy it into `sis-06/code/` unchanged (no `.git`, no
     `node_modules`), commit `sis-06: starting version, unchanged`, and record that commit's hash in
     §1 (`git rev-parse --short HEAD`).
   - **Building from nothing:** write `new` in §1. Your first commit is then the empty starting point.
4. Record the tools and the environment in §1: the OS, the browser, the editor, the runtime
   versions (`node --version`, `python --version`), and the low-code platform's plan.

---

## 4. The order of work

His eight tasks, one section of `report.md` each:

| # | Task | `report.md` | Time |
| --- | --- | --- | --- |
| 1 | Baseline and requirements | §1–§2 | ~40 min |
| 2 | Code-based implementation | §3 | ~90 min |
| 3 | Low-code or no-code implementation | §4 | ~90 min |
| 4 | Common test suite | §5 | ~40 min |
| 5 | Agentic code review | §6 | ~50 min |
| 6 | Security assessment | §7 | ~40 min |
| 7 | Compare the approaches | §8 | ~30 min |
| 8 | Final engineering decision and reflection | §9–§10 | ~30 min |
| — | AI evidence appendix | §11 | as you go |

**Write the eight test cases (Task 4) right after Task 1, before you build either version**, and
commit them: `sis-06: test cases before implementation`. The brief says "prepare them before
comparing solutions"; a suite written after the fact tends to test what was built, not what was
specified. **Time each phase as you go** (§8.1): setup, implementation, debugging and testing,
separately for both versions. Minutes you reconstruct afterwards are guesses.

---

## 5. Task 1 — baseline and requirements → `report.md` §1–§2

1. **Describe the user, the problem, the feature and its scope** in **150–250 words** (§2.1). What is
   in scope, and what is not.
2. **Four to six observable acceptance criteria** (§2.2), AC1–AC6. "Observable" means someone can
   watch it happen: "a request for 0 seats shows *Choose 1 to 4 seats* and changes nothing", not
   "the app is robust". Give each a **kind**: `normal`, `invalid input` or `failure`. At least one
   `invalid input` and at least one `failure` (brief: "including invalid input and failure
   handling").
3. **The feature contract** (§2.3): the inputs (with types and allowed ranges), the outputs, the
   rules, the error feedback, and **at least three example rows** with the expected result. Both
   implementations are built from this contract and nothing else.

## 6. Task 2 — code-based implementation → `report.md` §3, `code/`

1. Implement the feature in source code (brief, slide 12): HTML/JavaScript, Python, or an existing
   project of yours.
2. **Separate input validation, core logic and user-facing output** (§3.1): three parts you can
   point at, normally three files or three functions. Name the file for each; the checker looks for
   it in `code/`.
3. **`code/README.md`**: how to build and run it, **with the commands in a code block**, as a
   stranger would type them (§3.2 repeats them).
4. **A working demonstration** (§3.3): at least one screenshot `evidence/code-….png` of the feature
   working on your own machine.
5. **Record your AI prompts, the substantive edits, and the decisions you made yourself** (§3.4):
   at least three rows, at least one `prompt` and at least one `decision`.

Commit as you go: `sis-06: code-based <what>`.

## 7. Task 3 — low-code or no-code implementation → `report.md` §4, `lowcode/`

1. **Recreate the SAME feature in a visual builder** (slide 14): the inputs, the rules, the outputs
   and the sample data of §2.3. Use the builder's expressions or formulas where the rules need them.
2. **Free plan only** (slide 15). In §4.1 write `free` and the plan's name (`free (Starter)`,
   `free Google account`).
3. **Export what the platform lets you export** into `lowcode/`: a CSV of the sheet, the app's JSON
   or XML export, a screenshot of every rule screen. If the platform exports nothing, write
   `lowcode/README.md` saying so, in at least fifteen words: the platform, what you tried, and where
   the configuration can be seen instead (brief: "source/export files where permitted").
4. **At least one screenshot** `evidence/lowcode-….png` of it working.
5. **Record the platform's restrictions and your workarounds** (§4.3), and **label clearly anything
   incomplete, mocked or simulated** (§4.4). "None" is an answer only if it is true.

## 8. Task 4 — common test suite → `report.md` §5

**At least EIGHT identical test cases**, T1–T8 (slide 16), run against both versions:

| Category | What it tests | At least |
| --- | --- | --- |
| `normal` | the ordinary use the feature exists for | one |
| `boundary` | the edges of an allowed range: the first and last allowed value, one past each | one |
| `invalid` | input the contract rejects: empty, wrong type, out of range | one |
| `repeated` | the same operation twice: a double click, a second submission, a duplicate | one |
| `error` | the error feedback the user sees when something fails | one |

For each case record the input, the **expected** result, the **code-based observed** result, the
**low-code observed** result, and a verdict for each side:

| Verdict | When |
| --- | --- |
| `PASS` | the observed result is the expected one |
| `FAIL` | it differs: write what you saw, not what you hoped |
| `SIMULATED` | the result was mocked, faked or typed in by hand, not produced by the implementation |
| `NOT RUN` | the case could not be run on that side: say why in the observed cell |

**Never count a simulated response as a passed test** (slide 17). A low-code observed result that
says "simulated", "mocked", "fake", "hard-coded" or "by hand" and a `PASS` verdict is a FAIL of check L7.

## 9. Task 5 — agentic code review → `report.md` §6

1. **Ask an AI coding assistant to review the code-based implementation without making automatic
   changes** (slide 18): Plan mode in Claude Code or Bolt.new, Ask mode in Cursor, or a chat with the
   files pasted. Afterwards `git status` must show no change. Write the prompt yourself. It must
   **say the assistant may not modify files** and it must **name the five areas**: correctness,
   security, maintainability, testing and failure handling. Paste what you sent and the answer,
   unedited, in §6.1.
2. **Investigate at least FIVE candidate findings** (slide 19). For each, open the file or run the
   case, then label it:

| Label | When |
| --- | --- |
| `confirmed` | you reproduced it: a code location (`code/logic.js:14`), a failing test, or steps anyone can repeat |
| `plausible` | it could be true, but you could not verify it ("plausible / unverified") |
| `unsupported` | the cited code or behaviour is not there, or contradicts what you see |

   A `confirmed` finding's evidence names a file in `code/` or a test case ID (T1…).
3. **Fix at least TWO meaningful confirmed issues where feasible** (§6.3, §6.4): the finding's
   number, what you changed, the diff (`git diff`), and the re-test (the real output, or the T-cases
   you ran again). If a fix is not feasible, write `not feasible` and why, in at least fifteen words.

Commit each fix: `sis-06: fix finding <n> - <what>`.

## 10. Task 6 — security assessment → `report.md` §7

1. **A simple threat model** (§7.1, slide 20): the assets, the trust boundaries, the attack
   surfaces, the likely misuse. For this feature, not for "a web app".
2. **Inspect five areas** (§7.2): input and output handling, injection or XSS exposure,
   permissions, public sharing (a low-code app shared "anyone with the link" is a finding), and
   secrets. For each: what you inspected, the result (`ok`, `issue` or `n/a`) and the evidence.
3. **SAST, DAST and SCA** (§7.3, slide 21). Explain each in your own words, then apply what is
   relevant to your project:
   - **SAST**, source inspection: reading the code for dangerous patterns (`innerHTML`, `eval`, string
     SQL), by hand or with a linter (`npx eslint`, `bandit`, `semgrep`).
   - **DAST**, safe runtime checks: running **your own** app and feeding it hostile input
     (`<script>alert(1)</script>`, a very long string, a negative number) and watching what happens.
   - **SCA**, dependency review: `npm audit`, `pip-audit`, or "no third-party dependencies" as the
     evidence.

   `n/a` is a result only with the reason (for example SCA on a project with no dependencies).
4. **Agent tool permissions and prompt-injection exposure** (§7.4): what your coding assistant was
   allowed to read, run and change, and where text a user types could reach a model as instructions.
   At least thirty words.

**Never scan a system without authorization** (slide 21): not the university's, not a classmate's,
not the platform's own servers. Your app, your machine or your free account.

## 11. Task 7 — compare the approaches → `report.md` §8

1. **Time, in minutes, per phase and per version** (§8.1): setup, implementation, debugging,
   testing. Whole numbers.
2. **The comparison matrix** (§8.2) with **evidence, not opinions** (slide 23): test pass count
   (written `N/M`, and it must equal your §5 table), customization, maintainability, security
   controls, portability and versioning, cost. "Easier" is an opinion; "the rule took 3 formula
   edits and has no diff in git" is evidence.
3. **Which approach you would select for this feature, and why** (§8.3), in at least forty words.
   Either answer is valid; one without evidence is not.

## 12. Task 8 — final engineering decision and reflection → `report.md` §9–§10

1. **Summarize** (§9.1) the confirmed defects, the fixes, the remaining limitations and the residual
   security risks.
2. **The release decision** (§9.2), for the version you selected: **Ready**, **Ready with
   conditions** or **Not ready**, justified in at least thirty words. **Ready is not allowed while a
   code-based case in §5 is `FAIL`.**
3. **The reflection** (§10): **150–200 words, in your own words, without the assistant**, on AI
   usefulness, the suggestions that were wrong, and what you verified yourself. Then **one
   improvement you would prioritize next**, on the line `**Next improvement:**`.

## 13. The AI evidence appendix → `report.md` §11

**At least two complete exchanges** (slide 29), normally the implementation and the review: the
tool and date, the exact model, the prompt summary, the output you used, the problems you found, the
changes you made, and the sources you verified it against.

---

## 14. Check your work

From inside `sis-06/`:

```text
python tests/check_sis.py
python tests/validate_submission.py
```

The checker runs 22 checks. **It never runs your code and never judges its quality.** It reads files:

| Checks | What they look at |
| --- | --- |
| **C1–C3** | `code/`: source files and a `README.md` with the commands in a code block (C1); clean: no `.env`, `node_modules`, virtual environment, nested `.git` or key-like string, under 10 MB (C2); `lowcode/`: an export, or a `README.md` saying why there is none (C3). |
| **E1–E2** | a real screenshot `evidence/code-…` (E1) and `evidence/lowcode-…` (E2). |
| **L1–L17** | The report: setup (L1), the description, 150–250 words (L2), AC1–AC6 with kinds (L3), the contract and examples (L4), the code-based structure, commands and AI record (L5), the low-code platform, configuration, restrictions and simulations (L6), the eight-case suite (L7), the read-only review prompt and answer (L8), five labelled findings (L9), two fixes (L10), the threat model and inspection (L11), SAST / DAST / SCA and agent permissions (L12), the times (L13), the matrix and the selection (L14), the release decision (L15), the reflection and next improvement (L16), two complete AI exchanges (L17). |

The first run on the untouched folder gives `0 PASS · 19 FAIL · 3 ERROR`. That is the intended
start.

**A FAIL you report and explain costs you nothing. One you hide costs the whole criterion.** List
every FAIL or ERROR you keep in `submission.yml` `known_fails` and explain it in §11's last table.

## 15. The declaration — `submission.yml`

Facts only. `checker.commit` is the commit you ran the checker at; the numbers are re-run at the
last commit of your pull request, and numbers that do not match cost the *Reflection & AI evidence*
criterion.

## 16. Submit

1. Push the branch: `git push -u origin sis-06`.
2. Open a Pull Request `sis-06 → main` in your own repository. Title: `SIS 06 — Code-Based vs
   Low-Code`. Write the description in the fixed shape from `SETUP.md` §4.
3. **Leave the PR open. Do not merge it.**
4. In the Teams assignment *SIS 06*: **+ Add work → Link → paste the pull request URL.**

The brief asks for an e-mail. **That does not apply to our groups.** The PR holds the report, both
implementations, the screenshots, the test table, the review log, the security checklist and the
appendix. Name, group, assignment and application go in `report.md` and `submission.yml`.

**Deadline:** Friday 11 December 2026, 23:59 (Almaty). Late submissions follow the course policy.

---

## 17. Grading — 2 points, 8 criteria × 0.25

| # | Criterion | Full 0.25 | Half 0.125 | Zero |
| --- | --- | --- | --- | --- |
| 1 | **Baseline & requirements** | User, problem, feature and scope in 150–250 words; 4–6 observable criteria with an invalid-input and a failure case; a contract with inputs, outputs, rules, errors and examples; the starting version and environment recorded | A criterion not observable, or the contract thin | No contract, or criteria nobody can check |
| 2 | **Code-based implementation** | Working feature with validation, logic and output separated; run commands that work; a screenshot; prompts, edits and own decisions recorded | Parts mixed together, or the record thin | Not working, or no evidence it runs |
| 3 | **Low-code implementation** | The same feature in a free builder from the same contract; configuration, export or why none; restrictions and workarounds; anything mocked or simulated labelled | A rule missing, or a limitation unstated | A different feature, a paid plan, or simulated behaviour passed off as working |
| 4 | **Common test suite** | 8+ identical cases covering normal, boundary, invalid, repeated and error; expected and both observed results; honest verdicts | A category missing, or an observed result vague | Fewer than eight, or a simulated result counted as a pass |
| 5 | **Agentic code review** | A read-only review across the five areas; 5+ findings, each checked and labelled; confirmed ones with code locations or tests; two meaningful fixes with diffs and re-tests, or why not feasible | A label without its check, or one fix unverified | The assistant's list pasted as confirmed, or changes it made by itself |
| 6 | **Security assessment** | A threat model for this feature; the five areas inspected with evidence; SAST, DAST and SCA explained and applied where relevant; agent permissions and prompt injection reviewed | Generic, or one area unexamined | Missing, or a scan of a system you were not authorized to test |
| 7 | **Comparison & decision** | Times measured per phase; a matrix with evidence on all six criteria, pass counts matching §5; a selection with reasons; defects, fixes, limitations and residual risks summarized; a release decision that follows from them | Opinions in place of evidence, or a decision with thin reasons | Missing, or Ready while a code-based case fails |
| 8 | **Reflection & AI evidence** | 150–200 words in your own words with specifics and one next improvement; 2+ complete exchanges; `AI_USAGE.md`; `sis-06` branch, 3+ own commits; open PR in the standard shape; `submission.yml` validating; no secrets or personal data | One element missing, or a generic reflection | Committed to `main`, PR merged, no disclosure, a reflection written by the assistant, **or declared checker numbers that don't match the re-run** |

**A FAIL you report and explain costs you nothing. One you hide costs the whole criterion.** Your
language, your platform and your assistant never affect the mark.

**Parts you write yourself.** The acceptance criteria, the labels, the verdicts, the threat model,
the selection, the decision and the reflection are your judgement. A part handed to the assistant
scores Not met, disclosed or not; a fabricated exchange, run, result or finding scores Not met.

**Not accepted (0 for the SIS):** a file upload or an e-mail instead of a pull-request link · a
report that is not in `sis-06/report.md` · a merged PR, a repository link or a branch with no PR ·
fabricated prompts, outputs, test results or findings · real credentials or personal data anywhere.

---

## 18. FAQ

**Which low-code platform?** Any free one that can hold your inputs, apply your rules and show your
outputs. A spreadsheet with formulas and a form in front of it is a valid no-code implementation.
Choose before you finalize the feature: if the builder cannot express a rule, change the feature,
not the contract halfway.

**The free plan blocks something I need.** Record it in §4.3 with your workaround. If there is no
workaround, the case is `NOT RUN` or `FAIL` on the low-code side, with the reason. That is a result,
not a failure of the assignment.

**The low-code builder generated the app with its own AI.** Allowed. Disclose it in `AI_USAGE.md`
and §11, and still check every rule against the contract.

**My low-code platform exports nothing.** Then `lowcode/README.md` says so (C3), and the screenshots
of the rule and data screens in `evidence/` carry the configuration.

**Can I use the Smart Campus app?** The brief says it is not required. If you use its code, choose a
feature you did not build in Weeks 10–12: not the availability check, which Practice #12 builds in
code and in low-code. Nothing is copied from those worksheets.

**Do I need automated tests?** The eight cases may be run by hand and recorded. An automated test is
welcome evidence for a confirmed finding and its fix, never required.

**The assistant changed files during the review.** Undo it (`git checkout -- code`), note it in
§6.1, and ask again read-only. An assistant that ignores "do not modify" is itself a finding for
§7.4.

**Where does the grader run my code?** It does not run it. It reads your report, the diff, your
screenshots and your pasted output, and re-runs only the checker.
