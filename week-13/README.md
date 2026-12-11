# Week 13 — Team Workflow: Issue, Branch, Review, Merge Gate

**Course:** AI-Driven Software Engineering (Fall 2026, KBTU SITE)
**Practice work #13** · 1 point · AI-use level: **D (AI-integrated, disclosure required)**
**Deadline:** Friday 11 December 2026, 23:59 (Almaty)

> **This week the change is small on purpose.** One sentence of your Smart Campus checker changes:
> the message a student sees for a 121-minute request. What you practise is everything around that
> sentence, the way a team ships it: two issues, a feature branch, tests before and after, a pull
> request, **a review by a classmate**, a simulated AI review, a plan for a background agent, and a
> merge that waits for the review gate.
>
> **You work in pairs, in your own repositories.** You author the change in your own `se-practice`.
> A classmate reviews your pull request, and you review theirs. Any student of this course can be
> your reviewer; working completely alone is not accepted, because **nobody approves their own
> change** (deck slide 22).
>
> **Your choices, frozen once made:** your project's language (whatever Week 12 used: TypeScript,
> JavaScript or Python), the assistant you use for the AI review and its exact model. **No paid
> subscription and no background-agent access are needed** (deck slide 16): the agent review is
> simulated in a chat, and the background-agent task is a plan, not a run.
>
> **Identical for everyone:** the fixed data and the seven cases C1–C7 (§3), the deck's agent-task
> prompt, the branch names, the verdict words and the file layout (§2).

---

## 1. The idea of this lab

Git records what changed. It does not decide whether a change should reach the shared branch. Teams
decide that with a workflow: an **issue** says what is wrong and when it counts as fixed, a
**branch** isolates the work, a **pull request** puts the diff, the tests and the conversation in
one place, and a **review gate** keeps a change out until someone other than its author has
checked it.

The lecture is about background agents: an agent that works in a sandbox while you do something
else, and returns a branch, a diff, test logs and a pull request. **That pull request lands in
exactly this workflow.** An agent's PR is reviewed like a classmate's, and is merged only when the
same gate is satisfied. This lab builds the gate first.

Two rules carry the whole lab:

> **Never accept an AI claim without independent verification** (deck slide 24).
> **If any gate fails, the answer is NO MERGE, and you write down why** (deck slide 29).

**Time budget:** ~50 min in class (Parts 0–3, with the instructor's demos and finding your
reviewer), + ~3 h at home.

---

## 2. Deliverables

By the deadline, your branch `week-13` must contain:

```
week-13/
├── README.md                  # this file (read-only)
├── lab-report.md              # THE worksheet: fill in all 10 sections
├── AI_USAGE.md                # AI disclosure (every week)
├── submission.yml             # machine-readable declaration: facts only
├── app/                       # your Smart Campus project (Part 0)
│   ├── README.md              #   setup and test instructions (Part 1)
│   ├── .gitignore             #   secrets and generated files excluded (Part 1)
│   └── …                      #   the 121-minute message and its regression test (Parts 3–4)
├── evidence/
│   ├── issues.png             # your two issues on a board or in the issue list (Part 2)
│   ├── before.png             # the 121-minute message before the change (Part 4)
│   ├── after.png              # the same request after the change (Part 4)
│   ├── pr-<any>.png           # the PR conversation: review comments, replies, approval (Parts 6, 9)
│   └── fix.diff               # the whole change, as a diff (Part 5)
└── tests/
    ├── check_workflow.py      # provided checker: do not edit
    └── validate_submission.py # provided validator for submission.yml: do not edit
```

And on GitHub, in your own repository: **two issues**, a **branch `fix/duration-feedback`**, and a
**pull request `fix/duration-feedback → week-13`**, reviewed by your classmate and merged (or left
open with NO MERGE and the reason, Part 9). Your submission is still the separate PR
`week-13 → main`, left open as every week.

Screenshots are `.png` or `.jpg`. **Never commit `node_modules/`, a virtual environment, a `.env`
file, or any real key, password, token or personal data.** `app/` stays under 10 MB.

---

## 3. The fixed data and the seven cases

The deck's scenario (slides 13–15): continue the Smart Campus Room Availability Checker. **The team
change is to improve the validation message for a 121-minute request. Do not alter booking
decisions or existing booking data.**

### 3.1 The data (Week 12's contract, unchanged)

```text
Room:            Room A-101 (fictional)
Bookings:        B1 10:00-11:00    B2 14:00-15:00     (the same day as the request)
Current time:    09:00 for every case
Room status:     blocked = no, unless a case says yes
Reason codes:    invalid_time  past_time  too_long  room_blocked  overlap  available
```

The rules and their order are Week 12's §3.3. A duration over 120 minutes is `too_long`. **That stays
`too_long`**: only the message changes.

### 3.2 The shared acceptance criteria (deck slide 15)

```text
AC1 start time is in the future.
AC2 duration is > 0 and <= 120 minutes.
AC3 overlapping bookings are unavailable.
AC4 blocked room is unavailable.
AC5 result is clear; bookings remain unchanged.
AC6 invalid inputs show understandable feedback.
```

The deck numbers them AC1–AC6, in the same order as Week 12's SC1–SC6. Quote them in your issues as
the deck spells them.

### 3.3 The new message for 121 minutes

Word it yourself. It must:

1. **say the limit**: 120 minutes;
2. **say what was entered**: the duration the student typed (121);
3. **say what to do**: for example, choose 120 minutes or less, or split the booking.

For example: `121 minutes is too long: a booking can last at most 120 minutes. Choose 120 or less.`
The reason code stays `too_long`, and nothing else on the page changes.

### 3.4 The seven cases (deck slide 21)

Every case uses the data of §3.1:

| ID | Case | Input | Expected |
| --- | --- | --- | --- |
| C1 | duration 0 | 11:30, 0 min | `invalid_time` |
| C2 | duration 120, the limit | 11:30, 120 min (ends 13:30) | `available` |
| C3 | duration 121, the change | 11:30, 121 min | `too_long`, with the new message |
| C4 | overlap, retested | 10:30, 60 min | `overlap` |
| C5 | blocked room, retested | 11:30, 60 min, blocked = yes | `room_blocked` |
| C6 | adjacent interval, retested | 13:00, 60 min (ends when B2 starts) | `available` |
| C7 | bookings unchanged | run C1–C6, then look at the bookings | still exactly B1 and B2 · `unchanged` |

You run all seven **twice**: on the baseline (before) and on your branch (after). **The reason code
of every case must be the same before and after.** Only C3's message changes. A Week 11 page that
takes an end time instead of a duration: enter the end that gives the duration (11:30–13:31 for C3).

---

## 4. Before class

- Your **Week 12** branch with `week-12/app/` and its tests passing (Week 11's if you did not finish
  Week 12: see Part 0).
- **A classmate's GitHub username.** You will add each other as collaborators. Agree on it before
  class if you can.
- An AI chat for Part 7 and Part 8 (any free one) and its exact model name.
- Python 3.8+ for the checker.

---

## 5. The lab

### Part 0 — Setup and your reviewer (~5 min)

1. `git checkout main && git pull && git checkout -b week-13`.
2. Bring your project over **before** you unzip anything:
   ```text
   mkdir week-13
   git checkout week-12 -- week-12/app
   git mv week-12/app week-13/app
   ```
   From Week 11, replace `week-12` with `week-11` in both lines. **Starting fresh** (no working
   project): put a small checker that implements Week 12's §3.3 in `week-13/app/`, with a test
   runner, and write `new` as the starting point in §1.
3. Unzip `Week_13.zip` into the root of your repository, so that `week-13/README.md` sits next to
   `week-13/app/`.
4. **Find your reviewer** and exchange GitHub usernames. On GitHub: your repository → **Settings →
   Collaborators → Add people** → their username. They accept the invitation from their e-mail or
   from github.com/notifications. Write both usernames in §1.

**Reviewers never push, never merge and never press "Commit suggestion" in someone else's
repository.** They comment, approve or request changes. The author does everything else.

### Part 1 — Task 1: the repository baseline (~10 min)

His slide 18 asks for a repository with a reproducible baseline. Your `se-practice` is that
repository; `week-13/app/` is the project.

1. Write `week-13/app/README.md`: **how to set the project up** (the install command, or "no
   dependencies") and **how to run its tests** (the exact command: `npm test`, `npx vitest run`,
   `python -m unittest`, …). Someone who has never seen your project must be able to follow it.
2. Write `week-13/app/.gitignore`: at least `.env` and the folders your project generates
   (`node_modules/`, `dist/`, `.venv/`, `__pycache__/`, `coverage/`: whichever apply; `SETUP.md` §5
   has a full list).
3. **Verify** that it works, from the repository root:
   ```text
   git check-ignore -v week-13/app/.env week-13/app/node_modules
   ```
   (use `.venv` or `__pycache__` instead of `node_modules` in a Python project). Paste the output into
   §2.1. A path that prints nothing is **not** ignored.
4. Run the existing tests and paste the real output into §2.2.
5. Commit: `week-13: baseline with README and .gitignore`. **This commit is your baseline.** Record
   its hash in §1 (`git rev-parse --short HEAD`), then `git push -u origin week-13`. The fix branch
   needs `week-13` on GitHub.

### Part 2 — Task 2: create and triage the issues (~10 min)

In your repository on GitHub, **Issues → New issue**, twice:

| | Issue #1 | Issue #2 |
| --- | --- | --- |
| Title | Improve feedback for invalid duration > 120 | Add a regression test for 121 minutes |
| Current behaviour | what the page shows now for 11:30, 121 min | no test pins the 121-minute message |
| Expected behaviour | the message of §3.3, reason code still `too_long` | a test that fails if the message or the code changes |
| Acceptance criteria | at least two, quoting AC2 and AC6 | at least two: C3 checked, C2 still `available` |

1. **Assign** each issue to yourself, and give each a **label** (`bug`, `enhancement`, `test`, …).
2. **Link them:** write `Related to #N` in Issue #2, with Issue #1's number.
3. Show their status on a **board** (Projects → New project → Board, add both issues) or in the issue
   list with the labels visible. Save `evidence/issues.png`.
4. Fill §3. GitHub numbers your issues itself: Issue #1 may get the number #4 if your repository had
   issues before. **Write the real numbers** everywhere.

Keep the scope small: one problem per issue, nothing else.

### Part 3 — Task 3: branch and implement (~15 min)

1. From `week-13`, create the branch: `git checkout -b fix/duration-feedback`.
2. **Change only the message** of §3.3 and any code it strictly needs. Booking logic, the order of
   the rules and the bookings B1 and B2 stay exactly as they are.
3. Commit with a meaningful message that **references the issue by its number**, e.g.
   `Explain the 120-minute limit for long requests (#4)`.
4. `git push -u origin fix/duration-feedback`. **Do not push the change to `week-13` directly.** It
   reaches `week-13` only through the pull request, after review.

**The fix branch changes files in `week-13/app/` and nothing else.** Your worksheet, screenshots and
`fix.diff` are committed on `week-13` (`git checkout week-13`; uncommitted edits to the worksheet
come with you when you switch). That keeps the pull request's diff to the change itself, which is
the first thing a reviewer checks.

### Part 4 — Task 4: add and run the tests (~25 min, at home)

1. **The regression test (Issue #2).** In your project's test suite, add a test for 11:30 + 121
   minutes that checks the reason code `too_long` **and** the new message (that it names 120). Name
   it with C3, e.g. `C3: 121 minutes is too_long and says the limit`. Commit with Issue #2's number.
2. Run the whole suite on the branch and paste the real output into §5.2.
3. Run the seven cases C1–C7 (§3.4) **on the baseline** and **on your branch** and fill §5.1: the
   reason code and the message you observed each time, and a verdict for the branch:

| Verdict | When |
| --- | --- |
| `PASS` | the observed reason code on the branch is the expected one (and, for C3, the message is the new one) |
| `FAIL` | it differs: write what you saw, not what you hoped |
| `NOT RUN` | the case could not be run: say why in the observed cell |

   The baseline is the commit of Part 1: `git stash` your work or `git checkout <baseline>` to see
   it, then come back with `git checkout fix/duration-feedback`.
4. Save `evidence/before.png` (the baseline page with 11:30, 121 min) and `evidence/after.png` (the
   same request on your branch).

### Part 5 — Task 5: open the pull request (~10 min, at home)

1. Save the whole change as a diff, from the repository root:
   ```text
   git diff <baseline> fix/duration-feedback -- week-13/app > week-13/evidence/fix.diff
   ```
   (`<baseline>` is your baseline hash.) Commit it on `week-13`. If a review makes you change the
   branch later, run the command again before Part 9.
2. On GitHub: **Pull requests → New** → base **`week-13`**, compare **`fix/duration-feedback`**.
   Not `main`.
3. **Title:** what the change does. **Description**, four headings (deck slide 22):
   `## Problem` (with both issue numbers, e.g. `#4` and `#5`), `## Changed files`, `## Test evidence`
   (C1–C7 and the suite's count) and `## Risks`. Drag `before.png` and `after.png` into it.
4. **Reviewers →** your classmate. You cannot approve your own PR, and you must not try.
5. Paste the URL and the description into §6.

### Part 6 — Task 6: the human code review (~20 min, in pairs)

**You are reviewed, and you review.**

**Your classmate reviews your PR.** They read the diff and the linked issues, and check behaviour,
security, readability and regression coverage. They leave **at least two substantive comments or
questions** ("looks good" is not one; "C2 is the boundary: is 120 still `available` after your
change?" is). You **answer every comment**, and push a fix to the branch if the comment is right.
They finish with **Approve, Request changes or a rejection, with one sentence of justification**.
Record it all in §7.1.

**You review their PR,** in their repository, the same way, and record it in §7.2: their PR's URL,
your comments, their answers, your decision and why.

Save at least one screenshot of the conversation on your PR: `evidence/pr-review.png` (more are
welcome: `pr-approval.png`, `pr-merged.png`).

### Part 7 — Task 7: simulate an AI-agent review (~20 min, at home)

No paid agent is needed: you simulate three reviewers in one chat (deck slide 12).

1. Give an AI chat the **diff** (`evidence/fix.diff`, pasted or attached), and this prompt or your
   own wording of it. It must say **read-only** and name **security, performance and tests**:

```text
Review this pull request diff in read-only mode: do not rewrite or modify any file. Review it three times, as three reviewers: a security reviewer (permissions, secrets, input risks), a performance reviewer (unnecessary work, regressions) and a test reviewer (missing cases, weak assertions). For each finding give the file and line, a severity (high, medium or low) and the evidence.
```

2. Paste what you sent and the answer, unedited, into §8.1.
3. In §8.2, **at least three findings, at least one from each reviewer**: the file and line, the
   severity, and your **classification** after you checked it yourself:

| Classification | When |
| --- | --- |
| `confirmed` | you reproduced it or found it in the code yourself: say how |
| `unverified` | it may be true, but you have not shown it yet: say what would show it |
| `unsupported` | the code or a test contradicts it, or what it describes is not in the diff |

   A finding copied as `confirmed` without saying what you checked is the mistake this task exists
   to catch.

### Part 8 — Task 8: design a background-agent task (~20 min, at home)

Plan the job you would give a background agent for **Issue #2**, if you had one. Nothing runs.

1. Send the deck's prompt (slide 28), **exactly as written**:

```text
Draft a bounded background-agent task for a 121-minute validation test. Use an isolated feature branch and fictional test data only. Allow only repository inspection, focused edits and local tests. Return a diff, test output and a reviewable PR description. Require human approval before merge; do not deploy.
```

   Give it your project's file list and test command too. Paste what you sent and the answer into §9.1.
2. Turn the answer into **your** task specification in §9.2 (deck slide 25): the goal (Issue #2's
   number), the **allowed files** (real paths in `app/`), the **allowed commands**, the **runtime
   limit**, the **sandbox**, what is **forbidden** (at least secrets, production access, deployment and
   a direct merge into `main` or `week-13`), what it **must return** (a branch, a diff, test logs and
   a pull request), **who approves**, and **how to roll back**. Change what the AI got wrong.

### Part 9 — Task 9: resolve and merge safely (~15 min, at home)

1. Resolve every review comment, rerun the tests, and write `evidence/fix.diff` again if the branch
   changed.
2. Go through the **review decision checklist** (deck slide 29) in §9.3: five gates, each `yes` or
   `no` with its evidence.
3. **Every gate `yes`:** merge the PR into `week-13` on GitHub (**Merge pull request**). Pull it
   locally (`git checkout week-13 && git pull`), record the merge commit's hash, and **close both
   issues** with a comment naming the PR: GitHub closes them by itself only on a merge into `main`.
   **Any gate `no`:** leave the PR open, write **NO MERGE**, the blocker and your next step. An honest
   NO MERGE scores the same as a merge.
4. Paste `git log --oneline --graph -n 12` of `week-13` into §9.3, and fill the **evidence trace**
   (§9.4, deck slide 27): issue → branch → commits → pull request → reviewer → test result.

### Part 10 — Reflection, declaration, submit (~15 min, at home)

1. In §10, 80–150 words in your own words, without the assistant: **what the collaboration
   prevented or improved** (deck slide 30). Name at least one issue (`#4`), case (`C3`) or review
   comment.
2. From inside `week-13/`, run `python tests/check_workflow.py`. Every FAIL or ERROR you keep goes in
   §9.5 with the reason.
3. Fill in `AI_USAGE.md`.
4. Commit, note the hash with `git rev-parse --short HEAD`, fill in `submission.yml`, run the
   validator, commit, push, and open the submission PR (§9 below).

---

## 6. Verdicts

```
PASS   the check found what it was looking for
FAIL   the content is there but wrong, or not enough of it
ERROR  it could not check: a file, a folder or a section is missing
```

The case verdicts of §5.1 (PASS / FAIL / NOT RUN), the review decisions and the classifications of
§8.2 are yours. The checker's verdicts are about your files.

---

## 7. Checking your work

From inside `week-13/`:

```text
python tests/check_workflow.py
```

It runs 21 checks:

| Checks | What they look at |
| --- | --- |
| **A1–A4** | `app/`: a test for 121 minutes that checks `too_long` and a message naming 120 (A1); `app/README.md` with setup and a test command (A2); `app/.gitignore` with `.env` and a generated folder (A3); `app/` clean: no `.env`, `node_modules/`, virtual environment, nested `.git` or key-like string, under 10 MB (A4). |
| **E1–E3, D1** | Real screenshots: `evidence/issues.png` (E1), `before` and `after` (E2), `pr-…` (E3). `evidence/fix.diff` (D1): a real diff of files in `app/` only, at most six files, a test line with 121, no key. |
| **L1–L13** | The worksheet: setup, both GitHub usernames (L1), the baseline: `.gitignore` verified, the tests run (L2), two issues, complete and linked (L3), the branch and its commits referencing them (L4), C1–C7 before and after, codes unchanged, C3's message new (L5), the PR into `week-13` with its four headings (L6), the review you received (L7), the review you gave (L8), the AI review: read-only, three reviewers, three classified findings (L9), the agent task: the deck's prompt as sent and the nine-row specification (L10), the merge gate and the decision (L11), the evidence trace, consistent with §3–§7 (L12), the reflection (L13). |

**The checker never runs your code and never opens GitHub.** It reads files. The grader opens your
pull requests. The first run on the untouched folder gives `0 PASS · 17 FAIL · 4 ERROR`. That is the
intended start.

---

## 8. The declaration — `submission.yml`

Facts only. From inside `week-13/`:

```text
python tests/validate_submission.py
```

- **`checker.commit` is the commit you ran the checker at**, on your `week-13` branch.
- **Your numbers are re-run at the last commit of your pull request.** Numbers that do not match cost
  the whole *Evidence and honesty* criterion, so run the checker again after any change.
- **`project.baseline_commit`** is the commit of Part 1, step 5.
- **A FAIL you report costs you nothing extra.** List it in `known_fails` and say why in §9.5.

---

## 9. Submit

1. Push the branch with `git push origin week-13`.
2. Open a Pull Request `week-13 → main` in your own repository. Title: `Week 13 — Team Workflow`.
   Write the description in the fixed shape from `SETUP.md` §4.
3. **Leave that PR open. Do not merge it.** The one PR you merge is `fix/duration-feedback →
   week-13`, after review (Part 9).
4. In the Teams assignment *Practice 13*: **+ Add work → Link → paste the `week-13 → main` pull
   request URL.**

The deck asks you to email screenshots to the main lecturer. **That does not apply to our groups.**
Your pull requests hold the screenshots, the issues, the review and the history.

**Deadline:** Friday 11 December 2026, 23:59 (Almaty). Late submissions follow the course policy.

---

## 10. Grading — 1 point, 4 × 0.25

| Criterion | Complete (0.25) when … | Checks it needs |
| --- | --- | --- |
| **Repository, issues and change** | `app/` with a README a stranger can follow and a verified `.gitignore`; the baseline tests run; two issues with current and expected behaviour, acceptance criteria, an owner, a label and a status, linked; a `fix/duration-feedback` branch whose commits reference them; only the message changed, shown before and after, in a focused diff | A2 A3 D1 E1 E2 L2 L3 L4 |
| **Tests and pull request** | The regression test for 121 minutes; C1–C7 on the baseline and the branch with unchanged reason codes and honest verdicts; the suite's real output; a PR into `week-13` with the problem, changed files, test evidence and risks, both issues linked | A1 E3 L5 L6 |
| **Reviews, agent task and merge** | A classmate's review on your PR (two substantive comments, your answers, a justified decision) and yours on theirs; the AI review read-only from three reviewers, three findings classified after your own check; the deck's agent-task prompt sent as written and a bounded task specification; the five gates answered and a merge only when all are met, or NO MERGE with the blocker | L7 L8 L9 L10 L11 |
| **Evidence and honesty** | §1 complete; no secrets or `node_modules`; the evidence trace consistent with your issues, commits and PR; §9.5 and §10 your own; `AI_USAGE.md` complete; `submission.yml` passes the validator and its numbers match the re-run; the `week-13 → main` PR open with 3 or more meaningful commits | A4 L1 L12 L13 |

**A FAIL you report and explain costs you nothing extra; one you hide costs the whole criterion.**
A criterion is Complete when the checks it names pass. A failing check you report and explain in
§9.5 can lower its own criterion to Partial, and never anything else. Your language and your
assistant never affect the mark.

**Not accepted:** approving your own PR, or a "review" by an account that is yours · a reviewer
pushing or merging in your repository · a booking decision changed (a reason code that differs
before and after) · a merge while a gate is `no` · the AI's findings copied as `confirmed` without a
check · "the tests pass" without the output · comments that do not exist on the PR · real names,
keys or personal data anywhere · the `week-13 → main` PR merged, a repo link, or an emailed
submission.

---

## 11. FAQ

**I have no partner.** Ask in the class chat, or ask the instructor to pair you. Your reviewer can be
any student of this course, from any group. Two students may review each other, or three may review
in a circle (A reviews B, B reviews C, C reviews A).

**My reviewer has not answered and the deadline is close.** Then the review gate is `no`: write NO
MERGE, the blocker ("no review by …") and what you did to get one. That is an honest result. A
self-approval or a second account of yours is not.

**My repository is private.** Adding the reviewer as a collaborator (Part 0) gives them access. The
grader already has access from earlier weeks.

**The fix PR merged, so `week-13` changed. Does my submission PR still work?** Yes. The
`week-13 → main` PR now shows the merged change too. That is the history the grader wants to see.

**GitHub did not close my issues when I merged.** It closes them automatically only on a merge into
the default branch (`main`). Close them by hand with a comment that names the PR (Part 9).

**My reviewer suggested a change with "Commit suggestion".** Do not let them commit it. Make the
change yourself and push it, and answer the comment. A reviewer's commit in your repository is
recorded.

**Can the AI write the issues or the PR description?** Yes, disclosed in `AI_USAGE.md`. The review
comments you give and receive, the classifications of §8.2 and the reflection are human work.

**Is the background agent supposed to run?** No. Part 8 is a specification another engineer could
hand to an agent. Running one is not required and earns nothing extra.
