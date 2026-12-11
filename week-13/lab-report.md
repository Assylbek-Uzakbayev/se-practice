# Week 13 — Lab report

**Name:** Узакбаев Асылбек

**Group:** MON 16-00

**Date:** 2026-12-11

## 1. Setup

|  |  |
| --- | --- |
| Starting point | week-11 |
| Baseline commit | e201bb8 |
| Stack | JavaScript, React, Vite, Vitest |
| Test command | `cd week-13/app && npm test` |
| My GitHub username | Assylbek-Uzakbayev |
| My reviewer's GitHub username | ullii04 |
| The classmate whose PR I review | ullii04 |
| AI chat | ChatGPT (Codex) |
| Its exact model | not displayed |

Paired with `ullii04`. Both GitHub reviews are labeled AI-assisted. Their links, the replies, and the actual gate status are recorded in §7 and §9. Week 12 was unavailable on the repository, so the course-approved Week 11 base was used.

## 2. Task 1 — the repository baseline

### 2.1 README and .gitignore

|  |  |
| --- | --- |
| Setup command | `npm ci` |
| Test command | `npm test` |
| What `app/.gitignore` excludes | `.env`, `node_modules/`, `dist/`, `.DS_Store` |

```text
week-13/app/.gitignore:3:.env	week-13/app/.env
week-13/app/.gitignore:1:node_modules/	week-13/app/node_modules
```

### 2.2 The baseline tests

Command run in `week-13/app`: `npm test`.

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week13-repo/week-13/app

 ✓ src/booking.test.js (20 tests) 5ms
 ✓ src/explain.test.js (11 tests) 8ms

 Test Files  2 passed (2)
      Tests  31 passed (31)
   Start at  18:15:50
   Duration  300ms (transform 61ms, setup 0ms, collect 82ms, tests 13ms, environment 0ms, prepare 146ms)
```

## 3. Task 2 — the issues

### 3.1 Two issues

|  | Issue #1 — the message | Issue #2 — the regression test |
| --- | --- | --- |
| GitHub number | [#12](https://github.com/Assylbek-Uzakbayev/se-practice/issues/12) | [#13](https://github.com/Assylbek-Uzakbayev/se-practice/issues/13) |
| Title | Explain why a 121-minute booking is rejected | Add a regression test for the 121-minute booking feedback |
| Current behaviour | The rejection message omits what was requested and how to recover. | Existing duration tests do not assert the C3 feedback. |
| Expected behaviour | Specify the duration and how to meet the 120-minute limit. | Pin the reason code and exact feedback with a focused test. |
| Acceptance criteria | AC1–AC6 and C7 unchanged except C3 wording. | C3 fails on baseline and passes on the feature branch. |
| Owner (assignee) | Assylbek-Uzakbayev | Assylbek-Uzakbayev |
| Labels | bug | enhancement |
| Status | Open | Open |
| Linked to | #13 | #12 |

### 3.2 The board

The [GitHub issue list screenshot](evidence/issues.png) shows #12 with the bug label and #13 with the enhancement label. Both issues are open and assigned.

## 4. Task 3 — the branch and the change

### 4.1 The branch

|  |  |
| --- | --- |
| Branch name | fix/duration-feedback |
| Created from | week-13 at e201bb8 |

### 4.2 Its commits

| Commit (short hash) | Message | Issue |
| --- | --- | --- |
| 0a9a80d | week-13: explain the duration limit (#12) | #12 |
| a9de3b1 | week-13: cover the 121-minute message (#13) | #13 |

### 4.3 The changed files

| File in app/ | Change | Reason |
| --- | --- | --- |
| app/src/checker.js | State the attempted duration and the limit. | Use the existing duration guard. |
| app/src/duration-feedback.test.js | Assert C3 reason and feedback. | Catch regressions to the old sentence. |

### 4.4 The message, before and after

|  |  |
| --- | --- |
| Before | Bookings cannot be longer than 120 minutes. |
| After | 121 minutes is too long. A booking can last at most 120 minutes. Choose 120 minutes or less. |

## 5. Task 4 — the tests

### 5.1 C1–C7, before and after

| ID | Input | Expected | Before: observed | After: observed | Verdict |
| --- | --- | --- | --- | --- | --- |
| C1 | Room A-101, 11:30–11:30 (0 min) | `invalid_time` | `invalid_time` — Start time must be earlier than end time. | `invalid_time` — Start time must be earlier than end time. | PASS |
| C2 | Room A-101, 11:30–13:30 (120 min) | `available` | `available` — Available | `available` — Available | PASS |
| C3 | Room A-101, 11:30–13:31 (121 min) | `too_long` with new feedback | `too_long` — Bookings cannot be longer than 120 minutes. | `too_long` — 121 minutes is too long. A booking can last at most 120 minutes. Choose 120 minutes or less. | PASS |
| C4 | Room A-101, 10:30–11:30 (overlaps B1) | `overlap` | `overlap` — This interval overlaps an existing booking (B1). | `overlap` — This interval overlaps an existing booking (B1). | PASS |
| C5 | Room A-101, 11:30–12:30, blocked flag on | `room_blocked` | `room_blocked` — This room is blocked and cannot be booked. | `room_blocked` — This room is blocked and cannot be booked. | PASS |
| C6 | Room A-101, 13:00–14:00 (touches B2) | `available` | `available` — Available | `available` — Available | PASS |
| C7 | Compare the room bookings after C1–C6 with the original B1 and B2 | `unchanged` | `unchanged` — Exactly B1 and B2 remain. | `unchanged` — Exactly B1 and B2 remain. | PASS |

Raw case probe outputs: [before](evidence/cases-before.log) and [after](evidence/cases-after.log).

### 5.2 The suite on the branch

`app/src/duration-feedback.test.js` — “C3: 121 minutes is too_long and the message explains the 120-minute limit.”

Command run in `week-13/app`: `npm test`.

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> smart-campus-room-checker@0.1.0 test
> vitest run


 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week13-repo/week-13/app

 ✓ src/duration-feedback.test.js (1 test) 5ms
 ✓ src/booking.test.js (20 tests) 6ms
 ✓ src/explain.test.js (11 tests) 10ms

 Test Files  3 passed (3)
      Tests  32 passed (32)
   Start at  18:17:51
   Duration  459ms (transform 92ms, setup 0ms, collect 173ms, tests 21ms, environment 1ms, prepare 269ms)
```

[Regression failure with the old copy](evidence/c3-red.log). The production build also completed.

### 5.3 Before and after

[Before](evidence/before.png) and [after](evidence/after.png) show Room A-101 and the interval 11:30–13:31. Both display Unavailable. The updated feedback shows 121 minutes, the 120-minute limit and the next action.

## 6. Task 5 — the pull request

|  |  |
| --- | --- |
| Pull request URL | https://github.com/Assylbek-Uzakbayev/se-practice/pull/14 |
| Base ← compare | week-13 ← fix/duration-feedback |
| Title | Week 13: Explain bookings longer than 120 minutes |
| Issues linked | #12 and #13 |

```text
## Problem
#12: the 121-minute booking feedback omits the duration and recovery instruction. #13: the wording needs a regression test.

## Changed files
- `week-13/app/src/checker.js`: explain the selected duration, 120-minute limit and next action.
- `week-13/app/src/duration-feedback.test.js`: pin C3’s reason code and feedback.

## Test evidence
Baseline: 31/31 Vitest tests. The new C3 test failed on the old message. Feature branch: 32/32 Vitest tests; C1–C7 passed before and after with unchanged reason codes and bookings. [Before](https://github.com/Assylbek-Uzakbayev/se-practice/blob/week-13/week-13/evidence/before.png) · [After](https://github.com/Assylbek-Uzakbayev/se-practice/blob/week-13/week-13/evidence/after.png).

## Risks
The patch only changes feedback on the existing duration rejection path. The 120-minute boundary and schedule are independently checked. Human review and approval are required before merge.
```

## 7. Task 6 — the human code review

### 7.1 The review I received

| Field | Evidence |
| --- | --- |
| Reviewer | ullii04 |
| GitHub approval | [Approved with explicit AI assistance](https://github.com/Assylbek-Uzakbayev/se-practice/pull/14#pullrequestreview-6305226934). |
| Screenshot | [GitHub approval and open state](evidence/pr-review.jpg). |

- [Initial review](https://github.com/Assylbek-Uzakbayev/se-practice/pull/14#pullrequestreview-6305097601) requested evidence that 120 minutes returns available (C2) and that the two bookings remain unchanged (C7).
- [Evidence reply](https://github.com/Assylbek-Uzakbayev/se-practice/pull/14#issuecomment-7632211275) linked the actual C2 and C7 output. The AI-assisted [follow-up](https://github.com/Assylbek-Uzakbayev/se-practice/pull/14#pullrequestreview-6305183396) repeated the request. The subsequent approval cited the [exact C2 line](evidence/cases-after.log#L7) and [exact C7 line](evidence/cases-after.log#L12) as justification.
- The GitHub status is Approved. Independent human review and approval have yet to be confirmed, so the human review gate is still open.

### 7.2 The review I gave

| Field | Evidence |
| --- | --- |
| The pull request I reviewed | https://github.com/ullii04/se-practice/pull/22 |
| Supplemental review | [AI-assisted comments](https://github.com/ullii04/se-practice/pull/22#pullrequestreview-6305148772) and [technical approval](https://github.com/ullii04/se-practice/pull/22#pullrequestreview-6305278487). |

- [Comment about the message](https://github.com/ullii04/se-practice/pull/22#discussion_r4892838977) asked to name minutes explicitly. The new revision says “Choose 120 minutes or less.”
- [Comment about C7](https://github.com/ullii04/se-practice/pull/22#discussion_r4892838987) asked the test to run the booking checks itself. The revision now runs C1–C6 against a copy and compares the two original bookings afterward.
- [Revised head](https://github.com/ullii04/se-practice/pull/22/commits/e8937407270bb24f3d849334be5525fdae38cfd0) was tested in an isolated checkout. [Raw output](evidence/peer-review-retest.log) records 42/42 passing tests. The peer addressed both suggestions in code; no written reply in the threads has been verified. The student's own review decision remains pending.

## 8. Task 7 — the simulated AI-agent review

### 8.1 The prompt and the answer

```text
Review this pull request diff in read-only mode: do not rewrite or modify any file. Review it three times, as three reviewers: a security reviewer (permissions, secrets, input risks), a performance reviewer (unnecessary work, regressions) and a test reviewer (missing cases, weak assertions). For each finding give the file and line, a severity (high, medium or low) and the evidence.

Diff supplied from evidence/fix.diff.
```

```text
Security / low / app/src/checker.js:41. The new value is the arithmetic duration of the submitted interval, and the UI renders the message as text. The diff adds no input sink, credential, permission or network operation. Confirmed by reading the return value and its JSX rendering.
Performance / low / app/src/checker.js:41. Computing the duration in the rejection message repeats a constant-time subtraction on an existing failure path. The diff adds no list traversal or repeated request. The patch leaves the existing overlap scan unchanged.
Tests / low / app/src/checker.js:41. The C3 test in app/src/duration-feedback.test.js:14–17 pins both the reason code and the exact user-facing message emitted by this line. The test failed with the old wording and passed after the fix. The separate C1–C7 probe covers boundary and schedule behavior; the browser evidence also checks the UI.
```

### 8.2 The findings, classified

| Reviewer | Finding | File and line | Severity | Classification | Verification |
| --- | --- | --- | --- | --- | --- |
| security | Plain text duration from the request | app/src/checker.js:41 | low | confirmed | Read the checker and JSX rendering. |
| performance | No additional schedule traversal | app/src/checker.js:41 | low | confirmed | Compared both paths in the diff. |
| tests | C3 regression catches obsolete feedback in the checker | app/src/checker.js:41 | low | confirmed | Compared the red and green test runs. |

## 9. Tasks 8–9 — the background-agent task, the merge, the evidence

### 9.1 The agent-task prompt and the answer

```text
Draft a bounded background-agent task for a 121-minute validation test. Use an isolated feature branch and fictional test data only. Allow only repository inspection, focused edits and local tests. Return a diff, test output and a reviewable PR description. Require human approval before merge; do not deploy.

Read app/src/checker.js and app/src/data.js, write app/src/duration-feedback.test.js, use npm test.
```

```text
Start an isolated task branch from the Week 13 base. Inspect the availability checker, its fixtures and the existing Vitest tests. Add one regression test using fictional Room A-101 and an interval of 11:30–13:31. Assert that the reason stays too_long, availability is false, and the message communicates the 121-minute duration and 120-minute limit. Run the focused test and the suite locally. Stop after 15 minutes. Return the branch, diff, commands, raw test output and PR text. Do not access production, credentials, deployment systems or personal data. Only a human may approve a merge.
```

### 9.2 My background-agent task

|  |  |
| --- | --- |
| Goal (the issue) | Add the C3 regression test tracked in #13. |
| Allowed files | Read app/src/checker.js, app/src/booking.js, and app/src/data.js. Write app/src/duration-feedback.test.js only. |
| Allowed commands | `git status`, `git diff -- week-13/app`, file reads, `npm test` and the focused Vitest run. |
| Runtime limit | 15 minutes. |
| Sandbox | Isolated local feature branch, fictional fixture data only, network disabled. |
| Forbidden | Secrets, production, deployment, direct merge and push to the base branches. |
| Must return | Branch name, focused diff, raw test output, and a pull request description. |
| Human approval | Stop for a classmate’s approval and the owner’s merge decision. |
| Rollback | Discard the isolated task branch or revert only its test commit if shared. |

### 9.3 The merge gate

| Gate | Met | Evidence |
| --- | --- | --- |
| Issue is clear and linked to the PR | yes | #12 and #13 are linked in PR #14. |
| Diff is focused; no secrets or unrelated changes | yes | The change and regression test are the only two files in the feature diff. |
| Required tests pass and evidence is visible | yes | Vitest 32/32 at a9de3b1 on the [rerun](evidence/feature-review-retest.log). C1–C7 and UI captures are also recorded. |
| Reviewer questions are answered | yes | The reply links the C2/C7 output and the later approval cites the same two checks. |
| Human reviewer approves before merge | no | GitHub records an explicitly AI-assisted approval. The classmate’s independent human approval has yet to be confirmed. |

**Decision:** NO MERGE

|  |  |
| --- | --- |
| Merge commit (if merged) | None |
| Blocker and next step | Ask the classmate to independently review the current diff and evidence, then record their own decision before reconsidering the merge. |

`git log --oneline --graph -n 8 origin/week-13`

```text
* 7c3aee5 week-13: record checker results and submission facts
* 061c3d8 week-13: document the verified workflow and pending pair review
* 8c52515 week-13: capture issues, C1–C7 runs and C3 browser evidence
* e201bb8 week-13: baseline with README and .gitignore
* a81e006 Initial commit: Completed Lab 2
```

### 9.4 The evidence trace

|  |  |
| --- | --- |
| Issue IDs | #12 and #13 |
| Branch | fix/duration-feedback |
| Commit IDs | 0a9a80d, a9de3b1 |
| Pull request | https://github.com/Assylbek-Uzakbayev/se-practice/pull/14 |
| Reviewer | ullii04. GitHub approval is recorded with explicit AI assistance; the course human review requirement remains pending. |
| Test result | 31/31 baseline, 32/32 feature branch, C1–C7 passed; new C3 regression failed on the old copy. |
| Final merge status | NO MERGE. PR #14 is open. |

### 9.5 Checks I am keeping as FAIL or ERROR

Checker result on the submission content: 16 PASS, 5 FAIL, 0 ERROR.

| Check | Reason |
| --- | --- |
| A1 | The C3 regression test is committed on the open feature branch. The merge gate keeps that test out of week-13 until human approval. |
| L4 | The checker looks for both files on week-13. The new test file is visible on the feature branch and is listed in the real PR diff. |
| L7 | AI-assisted activity is linked in §7.1. Independent classmate review and decision still need confirmation. |
| L8 | The peer PR and AI-assisted technical feedback are linked in §7.2. The student’s own review and peer replies are pending. |
| L13 | The student must write the 80–150 word personal reflection after the paired review. |


## 10. Reflection

<!-- Write your reflection below this line -->

[English reflection draft](reflection-draft.md) — AI-assisted working copy for the student to revise in their own words.

<!-- Student writes 80–150 words after the review exchange. Use an actual issue, case or reviewer comment and describe what it changed. -->
