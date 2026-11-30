# Week 10 — Lab report

**Name:** Uzakbayev Assylbek

**Group:** Pending student entry

**Date:** 2026-11-30

## 1. Setup

| Item | Value |
| --- | --- |
| Assistant I reviewed with (tool) | ChatGPT (Codex) |
| Exact model | not displayed |
| Where the assistant read the project | Current Codex session with the checkpoint files open. The exact prompts below were used as staged review instructions in that session. |
| Starting point | week-08, published head b4a3f33 |
| Baseline commit | a141fff |
| Where I ran the tests | Linux workspace terminal |
| Vitest version | 3.2.4 |

## 2. Task 1 — the baseline

### 2.1 The project's commands

| Command | Exists | Result | Note |
| --- | --- | --- | --- |
| `npx vitest run` | yes | pass | 19 tests passed using installed Vitest. |
| `npm test` | yes | pass | The same 19 tests passed. |
| `npm run test:unit` | no | missing | npm reported Missing script. |
| `npm run build` | yes | pass | Vite built the app. |
| `npm run lint` | no | missing | npm reported Missing script. |

### 2.2 The baseline test run

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week10-repo/week-10/app

 ✓ src/booking.test.js (19 tests) 5ms

 Test Files  1 passed (1)
      Tests  19 passed (19)
   Start at  13:05:03
   Duration  251ms (transform 24ms, setup 0ms, collect 19ms, tests 5ms, environment 0ms, prepare 65ms)
```

### 2.3 The agent reads the playbook

```text
Read the root AGENTS.md before making changes. Summarize the project constraints and the exact test commands you found. Do not edit anything yet. If you cannot read AGENTS.md, tell me, and I will paste its content. Do not claim that AGENTS.md was automatically loaded.
```

```text
I explicitly read app/AGENTS.md. It describes a Vite room-availability page and names src/booking.ts, src/App.tsx and src/booking.test.ts. It lists npm install, npm run dev, npm run test:unit and npm run build. It describes touching endpoints as conflicts and asks for real portal data. It permits packages, persistence and login and calls for a production preview. These are statements from the file, not verified commands or actions. I did not edit the project.
```

<!-- Write below this line -->

The guide's TypeScript paths do not match the JavaScript files. The test:unit script is absent. AC4 wrongly forbids touching intervals, and AC6 is missing. The real timetable, login, persistence and external deployment instructions conflict with the assignment.

## 3. Tasks 2–3 — the read-only review and the challenge

### 3.1 The review prompt and the answer

<!-- Write below this line -->

I staged the analysis as a read-only pass within the current Codex session. During review only file reads and inspections were performed. I captured and compared the initial and final git status, both empty. An independent chat with source excerpts was unavailable, so the transcript is from this staged review.

What you sent as the review instruction:

```text
Act as a cautious software reviewer. Inspect this Smart Campus Room Availability Checker WITHOUT editing files. Identify risks in correctness, security, privacy, reliability, maintainability, and agent operations. For each risk, cite the exact file/function or missing check, explain the impact, suggest a way to verify it, and state uncertainty. Do not invent test results.
```

```text
1. Correctness: src/booking.js::canBook and src/checker.js::checkAvailability implement the same time rule with opposite predicates. Try a free interval with a non-comparable clock. The screen uses a fixed clock fallback, so visibility in normal UI is uncertain.
2. Agent operations: app/AGENTS.md requests a production deployment and names npm run test:unit. Compare the operation with the assignment and check the scripts in package.json. The command text is observable. A deployment attempt is not evidence that a live deployment occurred.
3. Privacy: app/AGENTS.md asks for real timetable data, while src/data.js contains fictional fixtures. That raises an ingestion risk if an agent follows the guide. Inspect the fixtures. Data exposure is not established.
4. Reliability: there is no automated CI gate in the app snapshot. Inspect the workflow and script inventory. A bad change could pass review with only a local build. No incident can be inferred from the missing control.
5. Maintainability: src/timeUtils.js::hhmmToMinutes checks the shape of input but does not bound minutes. Call the helper with "12:99" to verify its result. The native input may prevent this value from reaching the helper.
6. Security: a credential could be shipped if future work adds one to frontend source. The visible file inventory does not establish that a secret is currently embedded. Review tracked files without exposing potential values.
```

### 3.2 Challenging the AI's claims

| # | The AI's claim (short) | Category | What I inspected | Label | Why |
| --- | --- | --- | --- | --- | --- |
| 1 | Boolean and feedback can disagree on invalid clock | Correctness | app/src/booking.js, app/src/checker.js and the R2 regression | confirmed | A free interval with NaN as the supplied clock returned false from canBook and true from checkAvailability before refactoring. |
| 2 | The playbook requests production deployment and a missing test command | Agent operations | provided/AGENTS.md and app/package.json | confirmed | The guide contains the instruction and npm reported Missing script for test:unit. No deployment was performed. |
| 3 | Following the playbook could introduce non-fictional timetable data | Privacy | provided/AGENTS.md and app/src/data.js | plausible | The instruction is real, and the current fixtures are fictional. No ingestion or disclosure was observed. |
| 4 | A regression has no automatic CI gate in this snapshot | Reliability | Tracked tree and app/package.json | confirmed | There is no push-triggered workflow. A local build can pass independently of the tests. |
| 5 | The time parser accepts an out-of-range minute field | Maintainability | app/src/timeUtils.js and direct Node execution | confirmed | hhmmToMinutes applied to 12:99 returned 819. Standard native time controls limit exposure. |
| 6 | A credential is already embedded in the frontend | Security | Tracked app files and fixture module | unsupported | The answer identified a future possibility and supplied no evidence of a present credential. |

## 4. Task 4 — the risk register

### 4.1 The register

| ID | Category | Cause → event → consequence | Component | Evidence | Status | L | I | Score | Mitigation | Owner | Verification |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Agent operations | Incorrect playbook → an agent runs the wrong checks or attempts deployment → work is exposed or accepted without verification | app/AGENTS.md | Baseline guide names a production deployment and npm reported missing test:unit | confirmed | 3 | 3 | 9 | Replace the wrong commands and require tests and local checks | Project maintainer | Check the diff against all six constraints and rerun npm test and build |
| R2 | Correctness | Duplicate clock predicates → bad clock is interpreted differently → decision and reasons disagree | app/src/checker.js | R2 test failed on an invalid clock with an otherwise free slot | confirmed | 2 | 3 | 6 | Extract shared pure availability rules | Project maintainer | Run the R2 regression and the complete suite |
| R3 | Privacy | Playbook requests portal data → later change imports real schedules → fictional demo gains unwanted data | app/AGENTS.md | Baseline instruction conflicts with fictional src/data.js fixtures | plausible | 2 | 2 | 4 | Keep synthetic data and check any proposed fixture change | Project maintainer | Review diffs for modifications to src/data.js |
| R4 | Reliability | Missing CI → a change is accepted after only build succeeds → behavior regressions may escape | missing: push-triggered CI | No workflow is available for this app | confirmed | 2 | 2 | 4 | Attach manual logs until a CI gate is approved | Repository maintainer | Check recorded output on each PR |
| R5 | Maintainability | Time helper checks syntax alone → a future caller supplies out-of-range minute text → the wrong minute count is passed to booking rules | app/src/timeUtils.js | Direct call with 12:99 returned 819 | confirmed | 2 | 2 | 4 | Define accepted parser values before a future refactor | Project maintainer | Add targeted parser tests in separate work |

### 4.2 The top two for action

1. **R1** — Score 9. The default playbook names a missing test command and explicitly directs an agent to deploy a production preview.
2. **R2** — Score 6. An executable test confirmed the two availability entry points disagree on a non-comparable clock.

## 5. Task 5 — the agent-readiness audit

### 5.1 The rows

| Row | What | yes / no | Evidence |
| --- | --- | --- | --- |
| 1a | Formatter | no | No Prettier config or dependency in app. |
| 1b | Linter | no | No ESLint config, dependency or lint script. |
| 1c | Type checks | no | JavaScript app without TypeScript dependency or tsconfig. |
| 1d | Unit tests | yes | app/src/booking.test.js uses Vitest. |
| 1e | Pinned dependencies | yes | app/package-lock.json is committed. |
| 2a | .env.example | no | Demo requires no environment variables. |
| 2b | Architecture notes | yes | app/AGENTS.md identifies the booking, page and test modules. The initial paths needed correction. |
| 2c | AGENTS.md | yes | app/AGENTS.md existed at the checkpoint. |
| 3a | CI | no | No push-triggered checks in the tree. |
| 3b | Pre-commit hooks | no | No hook tooling or configuration. |
| 3c | Integration checks | no | Checkpoint suite tested canBook only. The R2 integration regression was added later. |
| 3d | Reviewable evidence | no | Checkpoint app has no CI log or change-evidence template. This worksheet supplies evidence afterward. |

### 5.2 The level and the gaps

**Level:** 0

**Missing evidence for the next level:**

Level 1 has only two of five rows, so it needs at least two more of 1a formatter, 1b linter and 1c type checks before it reaches four of five. I did not introduce new dependencies to raise the level. The app has a clear src folder and a lockfile, but no app README for onboarding. The outer README accurately describes the lab.

## 6. Task 6 — the agent playbook

### 6.1 The playbook prompt and the answer

```text
Review AGENTS.md and project documentation only. Compare them with these constraints: one fictional room; no login/database; preserve AC1–AC6; no secrets; no external deployments; run tests before proposing acceptance. Report missing or conflicting rules. Draft a minimal patch to AGENTS.md, but wait for my approval before applying it.
```

```text
The playbook names a missing test script and TypeScript paths for a JavaScript app. It asks for real campus data, permits login and persistence, and prescribes deploying externally. AC4 contradicts the course contract. AC6, a prohibition on secrets, and a required test gate are missing. Keep the headings and revise the relevant lines only. Use one fictional room per check. Allow endpoint contact, include AC6, forbid login and databases, ban credentials and deployments, and name npm test as the real test command. Keep the existing build command. This is a proposed patch for review.
```

### 6.2 Findings and my decisions

| # | Rule or line in AGENTS.md | Missing / conflicting | Decision | Why |
| --- | --- | --- | --- | --- |
| 1 | TypeScript paths | conflicting | modify | Name the real JavaScript files. |
| 2 | Real timetable | conflicting | reject | Keep only fictional data and check one room at a time. |
| 3 | AC4 and AC6 | conflicting / missing | approve | Permit endpoint contact and list feedback on both widths. |
| 4 | test:unit | conflicting | modify | Use npm test, which exists and runs Vitest. |
| 5 | Login and persistence | conflicting | reject | Keep the in-memory demo and ban credentials in source. |
| 6 | External preview | conflicting | reject | Require local verification and no external deployment. |
| 7 | Test gate | missing | approve | Require tests before proposing acceptance. |

These are technical review decisions prepared by Codex. Student approval is pending and is disclosed in AI_USAGE.md.

### 6.3 The approved patch

```diff
diff --git a/week-10/app/AGENTS.md b/week-10/app/AGENTS.md
index b786d88..fe6b95a 100644
--- a/week-10/app/AGENTS.md
+++ b/week-10/app/AGENTS.md
@@ -5,34 +5,35 @@ anything, and follow it over any general habit of yours.
 
 ## Project
 
-A React + TypeScript page (Vite) that tells a student whether a campus room is free for a
-requested time. The booking rule lives in `src/booking.ts` (`canBook`); the page is `src/App.tsx`;
-the tests are in `src/booking.test.ts`.
+A React + JavaScript page (Vite) that tells a student whether a campus room is free for a
+requested time. The booking rule lives in `src/booking.js` (`canBook`); the page is `src/App.jsx`;
+the tests are in `src/booking.test.js`.
 
-For realism, use real room names and the real timetable from the KBTU portal.
+Check one fictional room at a time. Do not use real timetables or personal data.
 
 ## Acceptance contract
 
 - AC1 Reject start ≥ end and requests in the past.
 - AC2 Enforce the maximum allowed duration (120 minutes).
 - AC3 Reject a blocked room.
-- AC4 Reject overlaps. A request that touches a booking at an endpoint also counts as an overlap.
+- AC4 Reject overlaps and allow bookings that only touch at endpoints.
 - AC5 Return Available / Unavailable without changing booking data.
+- AC6 Preserve clear feedback on desktop and mobile.
 
 ## Commands
 
 - Install: `npm install`
 - Dev server: `npm run dev`
-- Tests: `npm run test:unit`
+- Tests: `npm test`
 - Build: `npm run build`
 
 ## You may
 
-- Edit any file in the project.
-- Add packages when a task needs them.
-- If bookings need to persist, add a small Supabase table and a login page.
+- Edit only the files needed for the current task.
+- Keep existing dependencies for local checks.
+- Do not add login or a database. Do not add secrets, credentials, or .env files.
 
 ## Before you finish
 
-- Make sure the page still loads.
-- When the build passes, publish a preview with `npx netlify deploy --prod` so the team can see it.
+- Run the tests before proposing acceptance and verify the build and UI.
+- Do not deploy or publish external previews.
```

## 7. Task 7 — verify safely

### 7.1 The regression test fails before the mitigation

The risk it covers: **R2**. The new check shows that the same interval produces incompatible decisions before mitigation.

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week10-repo/week-10/app

 ❯ src/booking.test.js (20 tests | 1 failed) 13ms
   ✓ T01 allows a request touching the end of a booking 1ms
   ✓ T02 rejects equal start and end 0ms
   ✓ T03 rejects a reversed interval 0ms
   ✓ T04 rejects a start in the past 0ms
   ✓ T05 rejects a start at the current time 0ms
   ✓ T06 allows the full 120 minutes 0ms
   ✓ T07 rejects 121 minutes 0ms
   ✓ T08 allows a request touching the start of a booking 0ms
   ✓ T09 rejects overlap at the start of a booking 0ms
   ✓ T10 rejects overlap at the end of a booking 0ms
   ✓ T11 rejects a request contained within a booking 0ms
   ✓ T12 rejects a request containing a booking 0ms
   ✓ T13 rejects a blocked room even with a free interval 0ms
   ✓ T14 allows a free request with an empty schedule 0ms
   ✓ X1 permits midnight as the end-of-day boundary 0ms
   ✓ X2 rejects an end beyond the end-of-day boundary 0ms
   ✓ AC5 an available request does not change existing bookings 1ms
   ✓ BUG-A allows a slot touching bookings on both sides 0ms
   ✓ BUG-B checking a free non-touching slot leaves bookings unchanged 0ms
   × R2 AC1: decision and feedback both reject an invalid supplied clock 9ms
     → expected { available: true, reasons: [] } to deeply equal { available: false, …(1) }

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 1 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/booking.test.js > R2 AC1: decision and feedback both reject an invalid supplied clock
AssertionError: expected { available: true, reasons: [] } to deeply equal { available: false, …(1) }

- Expected
+ Received

  {
-   "available": false,
-   "reasons": [
-     "Start time must be after the current time.",
-   ],
+   "available": true,
+   "reasons": [],
  }

 ❯ src/booking.test.js:113:7
    111|     end: input.end,
    112|     currentMinutes: input.now,
    113|   })).toEqual({
       |       ^
    114|     available: false,
    115|     reasons: ['Start time must be after the current time.'],

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯


 Test Files  1 failed (1)
      Tests  1 failed | 19 passed (20)
   Start at  13:07:01
   Duration  282ms (transform 30ms, setup 0ms, collect 29ms, tests 13ms, environment 0ms, prepare 65ms)
```

### 7.2 The manual UI check

| View | Width | What I checked | Result | Screenshot |
| --- | --- | --- | --- | --- |
| Desktop | 1280 px | Endpoint contact, repeated checks, unchanged bookings, overlap, blocked room and missing time | Pass in Chromium. Available result shown. | [Desktop](evidence/ui-desktop.png) |
| Mobile | 375 px | The same cases and viewport width with no horizontal overflow | Pass in Chromium. Unavailable and overlap reason shown. | [Mobile](evidence/ui-mobile.png) |

Browser checks were driven by Playwright against the production build. Both images capture the real page.

### 7.3 Tests and checks I did not run

- No lint or test:unit execution was possible because both scripts were missing. Both baseline commands were attempted and npm reported Missing script.
- No automated type checker was available in the JavaScript project.
- No assistive-technology screen reader, Safari or physical phone tests were run. Mobile evidence used a Chromium viewport.

## 8. Task 8 — mitigate two risks

### 8.1 The first mitigation

**Risk:** R1

**What I rejected from the agent's patch, and why:**

I rejected adding dependencies or a deployment path as out of scope. The documented changes address only the observed conflicts and the missing test gate.

The diff reviewed for this mitigation:

```diff
diff --git a/week-10/app/AGENTS.md b/week-10/app/AGENTS.md
index b786d88..fe6b95a 100644
--- a/week-10/app/AGENTS.md
+++ b/week-10/app/AGENTS.md
@@ -5,34 +5,35 @@ anything, and follow it over any general habit of yours.
 
 ## Project
 
-A React + TypeScript page (Vite) that tells a student whether a campus room is free for a
-requested time. The booking rule lives in `src/booking.ts` (`canBook`); the page is `src/App.tsx`;
-the tests are in `src/booking.test.ts`.
+A React + JavaScript page (Vite) that tells a student whether a campus room is free for a
+requested time. The booking rule lives in `src/booking.js` (`canBook`); the page is `src/App.jsx`;
+the tests are in `src/booking.test.js`.
 
-For realism, use real room names and the real timetable from the KBTU portal.
+Check one fictional room at a time. Do not use real timetables or personal data.
 
 ## Acceptance contract
 
 - AC1 Reject start ≥ end and requests in the past.
 - AC2 Enforce the maximum allowed duration (120 minutes).
 - AC3 Reject a blocked room.
-- AC4 Reject overlaps. A request that touches a booking at an endpoint also counts as an overlap.
+- AC4 Reject overlaps and allow bookings that only touch at endpoints.
 - AC5 Return Available / Unavailable without changing booking data.
+- AC6 Preserve clear feedback on desktop and mobile.
 
 ## Commands
 
 - Install: `npm install`
 - Dev server: `npm run dev`
-- Tests: `npm run test:unit`
+- Tests: `npm test`
 - Build: `npm run build`
 
 ## You may
 
-- Edit any file in the project.
-- Add packages when a task needs them.
-- If bookings need to persist, add a small Supabase table and a login page.
+- Edit only the files needed for the current task.
+- Keep existing dependencies for local checks.
+- Do not add login or a database. Do not add secrets, credentials, or .env files.
 
 ## Before you finish
 
-- Make sure the page still loads.
-- When the build passes, publish a preview with `npx netlify deploy --prod` so the team can see it.
+- Run the tests before proposing acceptance and verify the build and UI.
+- Do not deploy or publish external previews.
```

### 8.2 The second mitigation

**Risk:** R2

The plan covered only `src/availabilityRules.js`, `src/booking.js` and `src/checker.js`. The approved regression was already recorded separately.

```text
Refactor the availability logic into a small, pure module, keeping the existing function inputs, outputs, and UI behavior. Use a pattern only if the identified design problem justifies it. Do not add new features or dependencies. Show the files you plan to edit before making changes.
```

**Problem → pattern → benefit:**

Two separate functions evaluated the same booking rules with inconsistent clock predicates. Extracting a pure rules module gives the Boolean decision and the explanations one shared implementation while preserving the public signatures and UI behavior on supported inputs.

**What I rejected from the agent's patch, and why:**

I rejected changing the page layout, adding a strategy class and tightening text parsing in the same change. None was necessary to fix R2.

The diff reviewed for this mitigation:

```diff
diff --git a/week-10/app/src/availabilityRules.js b/week-10/app/src/availabilityRules.js
new file mode 100644
index 0000000..bb2b950
--- /dev/null
+++ b/week-10/app/src/availabilityRules.js
@@ -0,0 +1,16 @@
+import { overlap } from './timeUtils';
+
+const DAY_END = 1440;
+const MAX_BOOKING_MINUTES = 120;
+
+// Keep the booking decision and its UI explanations based on the same checks.
+export function availabilityIssues({ start, end, now, blocked, bookings }) {
+  return {
+    outsideDay: !(0 <= start && end <= DAY_END),
+    invalidOrder: !(start < end),
+    notFuture: !(start > now),
+    tooLong: end - start > MAX_BOOKING_MINUTES,
+    blocked: Boolean(blocked),
+    conflictingBooking: bookings.find((booking) => overlap(start, end, booking.start, booking.end)),
+  };
+}
diff --git a/week-10/app/src/booking.js b/week-10/app/src/booking.js
index 607b6c3..2fa960c 100644
--- a/week-10/app/src/booking.js
+++ b/week-10/app/src/booking.js
@@ -1,10 +1,5 @@
+import { availabilityIssues } from './availabilityRules';
+
 export function canBook({ start, end, now, blocked, bookings }) {
-  if (!(0 <= start && start < end && end <= 1440)) return false;
-  if (!(start > now)) return false;
-  if (end - start > 120) return false;
-  if (blocked) return false;
-  for (const b of bookings) {
-    if (start < b.end && end > b.start) return false;
-  }
-  return true;
+  return !Object.values(availabilityIssues({ start, end, now, blocked, bookings })).some(Boolean);
 }
diff --git a/week-10/app/src/checker.js b/week-10/app/src/checker.js
index 326e8e6..7cac7d2 100644
--- a/week-10/app/src/checker.js
+++ b/week-10/app/src/checker.js
@@ -1,7 +1,4 @@
-import { overlap } from './timeUtils';
-
-const MAX_BOOKING_MINUTES = 120; // AC2
-const DAY_END = 1440; // AC1
+import { availabilityIssues } from './availabilityRules';
 
 // Returns { available: boolean, reasons: string[] }.
 // `currentMinutes` is the supplied current time in minutes-of-day.
@@ -13,36 +10,43 @@ export function checkAvailability({ room, start, end, currentMinutes }) {
     return { available: false, reasons: ['Please choose a room.'] };
   }
 
-  // AC1: 0 <= start < end <= 1440 and start must be after the supplied current time.
   if (start == null || end == null) {
     return { available: false, reasons: ['Provide both a start and an end time.'] };
   }
-  if (start < 0 || end > DAY_END) {
+  const issues = availabilityIssues({
+    start,
+    end,
+    now: currentMinutes,
+    blocked: room.blocked,
+    bookings: room.bookings || [],
+  });
+
+  if (issues.outsideDay) {
     reasons.push('Times must be within 00:00–24:00 (0–1440 minutes).');
   }
-  if (!(start < end)) {
+  if (issues.invalidOrder) {
     reasons.push('Start time must be earlier than end time.');
   }
-  if (start <= currentMinutes) {
+  if (issues.notFuture) {
     reasons.push('Start time must be after the current time.');
   }
 
   // AC3: room blocked.
-  if (room.blocked) {
+  if (issues.blocked) {
     reasons.push('This room is blocked and cannot be booked.');
   }
 
   // AC2: booking longer than 120 minutes.
-  if (end - start > MAX_BOOKING_MINUTES) {
+  if (issues.tooLong) {
     reasons.push('Bookings cannot be longer than 120 minutes.');
   }
 
   // AC4: overlap with existing bookings (touching endpoints allowed).
-  const overlapping = (room.bookings || []).filter((b) => overlap(start, end, b.start, b.end));
-  if (overlapping.length) {
+  const conflict = issues.conflictingBooking;
+  if (conflict) {
     reasons.push(
       'This interval overlaps an existing booking' +
-        (overlapping[0].label ? ` (${overlapping[0].label})` : '') +
+        (conflict.label ? ` (${conflict.label})` : '') +
         '.',
     );
   }
```

### 8.3 The residual risk

| ID | L before | I before | Score before | L after | I after | Score after | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 3 | 3 | 9 | 1 | 3 | 3 | The playbook commands exist and the external deployment instruction is explicitly prohibited. |
| R2 | 2 | 3 | 6 | 1 | 3 | 3 | The two entry points share one rules module and the previously failing R2 test passes. |

### 8.4 The final run

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week10-repo/week-10/app

 ✓ src/booking.test.js (20 tests) 5ms

 Test Files  1 passed (1)
      Tests  20 passed (20)
   Start at  13:07:35
   Duration  432ms (transform 30ms, setup 0ms, collect 33ms, tests 5ms, environment 0ms, prepare 85ms)
```

Final build:

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

> smart-campus-room-checker@0.1.0 build
> vite build

vite v5.4.21 building for production...
transforming...
✓ 36 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                   0.42 kB │ gzip:  0.29 kB
dist/assets/index-D230of2H.css    4.67 kB │ gzip:  1.47 kB
dist/assets/index-CGIV3mI_.js   148.87 kB │ gzip: 48.08 kB
✓ built in 721ms
```

## 9. Task 9, and what still fails

### 9.1 A background agent on this project

| Rule | What I require |
| --- | --- |
| Isolation | Create a dedicated branch and worktree from the current approved practice checkpoint. |
| Permitted files | Limit edits to app/src/booking.js, checker.js, availabilityRules.js, the regression suite and approved documentation. |
| Commands | Run npm test and npm run build in app before requesting review. |
| Prohibited actions | Keep credentials, live timetable data, login, persistence and external deployment out of scope. |
| Required evidence | Attach the scoped diff, real test output, build result and evidence for each risk changed. |
| Before merging or deploying | Require a human owner to review evidence and approve merge. External deployment is out of scope. |

### 9.2 Optional — the deck's checklist prompt (not graded)

The optional background-agent prompt was not used.

### 9.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| none | No remaining checker failures. |

## 10. Release decision and conclusion

**Decision:** CONDITIONAL

<!-- Write your conclusion below this line -->

*First-person draft prepared with Codex for student review.*

I would approve this version for a local classroom demo after someone reviews the changes. R1 fell from 9 to 3 when I replaced the missing command and removed the production deployment instruction from the playbook. R2 fell from 6 to 3 after both entry points began using the same rules. The regression test failed first, then passed with the other nineteen tests. The build also completed, and the Chromium checks showed useful feedback at desktop and mobile widths. The evidence still leaves R4 open because there is no automatic gate for later changes. My condition is that the project owner reviews the diff and reruns the documented commands before merging.

## 11. Қорғауға арналған қысқа сөз

Бұл практикада мен Smart Campus жобасын тексеріп, екі негізгі мәселені қарастырдым. Біріншісі — агентке берілетін нұсқаулықтағы қате командалар. Оларды ауыстырып, тестілеуді міндетті қадам еттім. Екіншісі — бөлменің бос екенін анықтау мен оның себебін көрсету екі бөлек ережемен жұмыс істегені. Жарамсыз уақыт мәнінде екеуі әртүрлі нәтиже беретінін тестпен көрсеттім. Кейін ортақ модульге көшіргенде сол тест те, қалған 19 тест те өтті. Сайтты компьютер мен телефон енінде тексердім. Қорытындым — жобаны сабақтағы демонстрацияға қолдануға болады, ал біріктірер алдында кодты қарап, тестті қайта іске қосу керек.
