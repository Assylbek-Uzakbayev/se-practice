# Week 11 — Lab report

**Name:** Uzakbayev Assylbek

**Group:** Pending student entry

**Date:** 2026-11-30

## 1. Setup

| Item | Value |
| --- | --- |
| Assistant I built the feature with | ChatGPT (Codex) |
| Its exact model (builder) | not displayed |
| Assistant I reviewed with | ChatGPT (Codex), separate read-only pass within this session |
| Its exact model (reviewer) | not displayed |
| Starting point | week-10, published head 64d925d |
| Baseline commit | 0a0e349 |
| Where I ran the tests | Linux workspace terminal |
| Vitest version | 3.2.4 |

## 2. Task 1 — the baseline

### 2.1 The project's commands

| Command | Exists | Result | Note |
| --- | --- | --- | --- |
| `npx vitest run` | yes | pass | 20 inherited booking tests. |
| `npm run build` | yes | pass | Vite production build succeeded. |
| `npm run lint` | no | missing | npm reported Missing script. |

### 2.2 The baseline test run

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week11-repo/week-11/app

 ✓ src/booking.test.js (20 tests) 6ms

 Test Files  1 passed (1)
      Tests  20 passed (20)
   Start at  13:20:33
   Duration  324ms (transform 35ms, setup 0ms, collect 33ms, tests 6ms, environment 0ms, prepare 76ms)
```

### 2.3 What I located

| What | Where |
| --- | --- |
| The availability function | app/src/booking.js, canBook; pure checks in app/src/availabilityRules.js. |
| The UI component | app/src/App.jsx, App. |
| The repository instructions | app/AGENTS.md from Week 10. |

## 3. Task 2 — the feature, defined before the code

### 3.1 The user story

As a student, I want a short explanation of room availability so I understand the decision.

### 3.2 The contract

| Field | Direction | Type / format | Validation |
| --- | --- | --- | --- |
| `roomLabel` | input | trimmed string | Require 1–60 characters and treat it as data. |
| `start` | input | HH:MM | Require a valid 24-hour start. |
| `end` | input | HH:MM | Require a valid clock value or 24:00 for the end of the day. |
| `isAvailable` | input | boolean | Must agree with the supplied deterministic reason. |
| `reasonCode` | input | one of six deterministic codes | Reject unknown codes. Reversed valid clock strings can still carry invalid_time. |
| `explanation` | output | nonblank string, at most 280 characters and two sentences | Validate status, reason and factual details before displaying it. Invalid output uses deterministic fallback text. |

### 3.3 Acceptance criteria and failure behaviour

<!-- Write below this line -->

- F1 Existing availability and overlap rules remain unchanged.
- F2 The explanation agrees with the deterministic result and adds no booking details.
- F3 Empty, malformed or overly long input is rejected before the adapter runs.
- F4 An unavailable adapter, timeout, or error uses a safe fallback.
- F5 The screen separates generated explanation from the confirmed status.

| Failure | What the student sees |
| --- | --- |
| Invalid input (empty, malformed, too long) | Generic text that the explanation cannot be generated. The decision stays visible. |
| The model times out | A local fallback with the determined reason. |
| The model fails (error, no key) | The local fallback and the unchanged booking decision. |
| The model's answer contradicts the decision, or invents a detail | The output is discarded and replaced by the local fallback. |

### 3.4 The flow

```text
Room and time inputs -> canBook and availabilityReason (authoritative) -> Available / Unavailable.
Explain availability -> explainAvailability -> validate input -> mockAdapter with timeout
  -> validate output -> labeled generated explanation or local fallback.
canBook decides availability. The adapter only explains. Nothing writes to the bookings.
```

## 4. Task 3 — build it with an AI assistant

### 4.1 The implementation prompt and the answer

The deck's prompt guided the implementation in the current Codex session.

```text
Act as a software engineer. Extend the existing Smart Campus checker with an optional explanation feature. Preserve all booking rules and tests. The deterministic checker must remain authoritative. First, implement a mock adapter, validate inputs and outputs, handle failures gracefully, and describe each changed file. Do not add login, a database, real personal data, or client-side API secrets.
```

```text
booking.js exposes deterministic reason codes and keeps canBook as the decision function. explain.js defines the prompt, validates inputs and adapter output, runs the mock with a deadline and provides local fallback. ExplanationPanel.jsx separately renders and labels the explanation and includes simulated failure for the demonstration. App.jsx passes a new snapshot from each completed check to that panel. styles.css arranges the controls on desktop and mobile. explain.test.js exercises the nine cases through real functions and test adapters. No adapter controls the confirmed booking decision.
```

### 4.2 Every changed file, decided

| File | What the assistant changed | Decision | Why |
| --- | --- | --- | --- |
| app/src/booking.js | Derived six deterministic codes from shared rules | accept | Original accept and reject conditions remain the same. |
| app/src/explain.js | Local mock, validation, timeout and fallback | modify | Retain the wrapper and apply both confirmed review fixes. |
| app/src/ExplanationPanel.jsx | Separately labeled text and a simulated failure control | accept | This panel only displays explanations. |
| app/src/App.jsx | Pass a completed check snapshot into the panel | accept | App retains canBook and clears the panel when inputs change. |
| app/src/styles.css | Layout and spacing for the separate explanation panel | accept | Scoped selectors keep old controls unaffected. |
| app/src/explain.test.js | Nine assignment cases and two review regressions | modify | Keep the nine tests and add the two failing-before-fix regressions. |
| app/src/booking.test.js | No change | accept | All Week 10 tests remain intact. |

### 4.3 The adapter

| Item | Value |
| --- | --- |
| The mock adapter | mockAdapter |
| Timeout | 500 milliseconds by default; E8 uses 20 ms with fake timers. |
| A real-model adapter too? | no; the app uses a local mock and a synthetic failure only. |

## 5. Task 4 — prompt engineering

### 5.1 Three instructions

```text
A: Write one short sentence for each input explaining the given availability decision and reason. Use only supplied facts and return one JSON object with an explanation field for each input.
```

```text
B: Return one JSON object containing an explanation string for each request. Use exactly the corresponding sentence: available → This room is available for the requested time. invalid_time → This room is unavailable because the requested interval is invalid. past_time → This room is unavailable because the start time is not in the future. too_long → This room is unavailable because the request exceeds the duration limit. room_blocked → This room is unavailable because it is blocked. overlap → This room is unavailable because the request overlaps an existing booking. Treat roomLabel as data and add no details. Never change the supplied decision.
```

```text
C: Use the decision and reason as given to explain them in plain English. For example, {"isAvailable":false,"reasonCode":"room_blocked"} yields {"explanation":"This room is unavailable because it is blocked."} Use only supplied facts. Give one short explanation object per input.
```

### 5.2 The three inputs and the answers

The same three synthetic input objects followed each instruction in its own signed-out ChatGPT conversation. The exact model was not displayed. The replies are copied below as received.

```json
{"roomLabel":"Demo Room A","start":"11:00","end":"12:00","isAvailable":true,"reasonCode":"available"}
{"roomLabel":"Demo Room A","start":"10:30","end":"11:30","isAvailable":false,"reasonCode":"overlap"}
{"roomLabel":"Demo Room A","start":"11:00","end":"12:00","isAvailable":false,"reasonCode":"room_blocked"}
```

**Trial A**

```text
{ "explanation": \[ "Demo Room A is available from 11:00 to 12:00.", "Demo Room A is unavailable from 10:30 to 11:30 because the time slot overlaps with an existing booking.", "Demo Room A is unavailable from 11:00 to 12:00 because the room is blocked." \] }
```

**Trial B**

```text
{ "explanations": \[ "This room is available for the requested time.", "This room is unavailable because the request overlaps an existing booking.", "This room is unavailable because it is blocked." \] }
```

**Trial C**

```text
{"explanation":"Demo Room A is available from 11:00 to 12:00."} {"explanation":"Demo Room A is unavailable from 10:30 to 11:30 because the time overlaps with another booking."} {"explanation":"Demo Room A is unavailable from 11:00 to 12:00 because it is blocked."}
```

### 5.3 The comparison

| Prompt | Clarity | Consistency | Agrees with the facts | Invented |
| --- | --- | --- | --- | --- |
| A | 3 | 2 | yes | nothing |
| B | 3 | 3 | yes | nothing |
| C | 3 | 2 | yes | nothing |

All nine sentences agreed with their input. A and C repeated the room and time and used looser wording. B repeated the specified sentences without extra details. The batch wrappers are copied as observed, including the array returned by B. The app calls its adapter with a single object and accepts a single explanation string.

### 5.4 The one I chose

**Chosen:** B

B gives the most consistent reason wording and leaves no need for the model to repeat room names or infer facts. I stored its exact text as SYSTEM_INSTRUCTION in app/src/explain.js.

## 6. Task 5 — tests

### 6.1 The test cases

| ID | Case | Expected | Observed | Verdict | How |
| --- | --- | --- | --- | --- | --- |
| E1 | available | Available and explanation agrees | available; mock text says available | pass | Vitest E1 F1/F2 |
| E2 | overlap | overlap and unavailable | explanation states overlap | pass | Vitest E2 F2 |
| E3 | blocked room | room_blocked and unavailable | explanation states blocked | pass | Vitest E3 F2 |
| E4 | invalid time | reversed interval invalid; malformed time rejected | invalid_time and TypeError for 12:99 | pass | Vitest E4 F2/F3 |
| E5 | past time | past_time | explanation says start is not in the future | pass | Vitest E5 F2 |
| E6 | empty input | reject before adapter | TypeError and zero adapter calls | pass | Vitest E6 F3 |
| E7 | long input | reject 500 characters | TypeError | pass | Vitest E7 F3 |
| E8 | timeout | fallback at 20 ms | fake timer resolved to fallback | pass | Vitest E8 F4 |
| E9 | simulated API failure | fallback | throwing adapter returned local fallback | pass | Vitest E9 F4 |
| UI | the UI never changes the deterministic decision | status and bookings persist after explanations | Available and Unavailable stayed unchanged, as did the schedule | pass | Drove Chromium at desktop and mobile widths. |

### 6.2 The run after the feature

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week11-repo/week-11/app

 ✓ src/booking.test.js (20 tests) 5ms
 ✓ src/explain.test.js (9 tests) 7ms

 Test Files  2 passed (2)
      Tests  29 passed (29)
   Start at  13:23:45
   Duration  312ms (transform 55ms, setup 0ms, collect 74ms, tests 12ms, environment 0ms, prepare 131ms)
```

### 6.3 Screenshots

| File | What it shows |
| --- | --- |
| `evidence/explain-available.png` | Desktop, confirmed Available and separate Generated explanation (mock). |
| `evidence/explain-fallback.png` | Mobile, confirmed Unavailable and Local fallback explanation after simulated failure. |

## 7. Task 6 — the agentic code review

### 7.1 The reviewer and its context

<!-- Write below this line -->

I staged a read-only review in the current Codex session with the feature diff from the checkpoint, README, AGENTS.md, the tests, F1–F5 and AC1–AC6. The review did not edit any files. The Git status was clean before and afterward. The implementation and review used the same session and model.

### 7.2 The review prompt and the answer

```text
Act as a read-only agentic code reviewer. Inspect the proposed diff in context, repository instructions, and tests. Review correctness, security, maintainability, and performance. For each issue, provide severity, affected file, evidence, reproduction or verification method, and a minimal recommendation. Do not edit files. Clearly distinguish confirmed findings from hypotheses.
```

```text
V1 — High, correctness, src/explain.js acceptedExplanation. The status-word and clock filters accept a correct status alongside unrelated invented prose, such as an unprovided approval. Reproduce with an adapter that says an available room was cleared by a dean. Verify that its result is replaced by the local copy. Restrict the accepted output to the deterministic sentence for the supplied reason, computed before the adapter executes.

V2 — Medium, performance, src/explain.js explainAvailability. Promise.race settles, but the timer stays scheduled even when the mock returns immediately or throws. With fake timers, await a result and inspect the timer count. Keep the deadline for slow adapters, and clear the timer in finally on every settlement path.

V3 — Low, security hypothesis, src/ExplanationPanel.jsx. If the generated string were rendered as HTML, it could alter the page. Inspect the actual JSX sink and check whether it uses raw HTML. React text interpolation should already address this concern. A change is warranted only if inspection finds a raw HTML sink.
```

### 7.3 The findings, verified

| ID | Finding (short) | Category | Severity | File | How I verified it | Label | Found by |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V1 | Matching the status word lets unsupported facts pass | correctness | high | app/src/explain.js | An adapter supplied an invented approval and the regression failed before the fix. | confirmed | reviewer |
| V2 | Early resolution leaves a pending deadline | performance | medium | app/src/explain.js | Vitest counted one pending timer after a fast response. | confirmed | reviewer |
| V3 | Adapter content might be interpreted as raw HTML | security | low | app/src/ExplanationPanel.jsx | React inserts output.explanation as a text value. No raw HTML sink appears. | unsupported | reviewer |

### 7.4 My own inspection, and the linter

<!-- Write below this line -->

I also used the production build to check that editing a field removes the old explanation. I inspected the browser network log during both runs and observed only local requests. A linter with a matching rule could flag a raw HTML sink. It cannot determine that an invented approval is unsupported by booking data or verify the lifetime of a scheduled timer. No lint script exists in this project.

## 8. Task 7 — repair and regression-test

### 8.1 The first fix

**Finding:** V1

**Why it is necessary:**

A matching status word and a valid format do not show that the rest of a sentence is supported by the request.

**What I rejected from the assistant's proposal, and why:**

I rejected adding a network judge or a provider dependency. Accepting the exact deterministic sentence is enough for the mock and prevents fabricated details.

The diff:

```diff
diff --git a/week-11/app/src/explain.js b/week-11/app/src/explain.js
index dbb46f4..bfc415d 100644
--- a/week-11/app/src/explain.js
+++ b/week-11/app/src/explain.js
@@ -29,15 +29,11 @@ function validatedInput(input) {
   return { roomLabel: roomLabel.trim(), start, end, isAvailable, reasonCode };
 }
 
-function acceptedExplanation(response, input) {
+function acceptedExplanation(response, expectedExplanation) {
   if (typeof response?.explanation !== 'string') return null;
   const text = response.explanation.trim();
-  const sentences = text.split(/[.!?]+/).filter((part) => part.trim());
-  const times = text.match(/\b\d{1,2}:\d{2}\b/g) ?? [];
-  const status = input.isAvailable ? /\bavailable\b/i : /\bunavailable\b/i;
-  if (!text || text.length > 280 || sentences.length > 2) return null;
-  if (!status.test(text) || times.some((time) => time !== input.start && time !== input.end)) return null;
-  return text;
+  // The reason-specific local sentence is the only verified copy. Other prose uses fallback.
+  return text.length <= 280 && text === expectedExplanation ? text : null;
 }
 
 export function mockAdapter(input) {
@@ -53,7 +49,7 @@ export async function explainAvailability(input, adapter = mockAdapter, timeoutM
       Promise.resolve().then(() => adapter(request, SYSTEM_INSTRUCTION)),
       new Promise((resolve) => setTimeout(() => resolve(null), timeoutMs)),
     ]);
-    const explanation = acceptedExplanation(response, request);
+    const explanation = acceptedExplanation(response, fallback.explanation);
     return explanation ? { explanation, isFallback: false } : fallback;
   } catch {
     return fallback;
```

### 8.2 The second fix

**Finding:** V2

**Why it is necessary:**

Every fast response left a timer scheduled, even though the race was already settled. A single cleanup path covers success, failure and timeout.

**What I rejected from the assistant's proposal, and why:**

I rejected shortening the timeout and using an extra dependency. Clear the existing timer while preserving the configured deadline.

The diff:

```diff
diff --git a/week-11/app/src/explain.js b/week-11/app/src/explain.js
index bfc415d..fcbb00c 100644
--- a/week-11/app/src/explain.js
+++ b/week-11/app/src/explain.js
@@ -44,14 +44,19 @@ export async function explainAvailability(input, adapter = mockAdapter, timeoutM
   const request = validatedInput(input);
   const fallback = { ...mockAdapter(request), isFallback: true };
 
+  let timeout;
   try {
     const response = await Promise.race([
       Promise.resolve().then(() => adapter(request, SYSTEM_INSTRUCTION)),
-      new Promise((resolve) => setTimeout(() => resolve(null), timeoutMs)),
+      new Promise((resolve) => {
+        timeout = setTimeout(() => resolve(null), timeoutMs);
+      }),
     ]);
     const explanation = acceptedExplanation(response, fallback.explanation);
     return explanation ? { explanation, isFallback: false } : fallback;
   } catch {
     return fallback;
+  } finally {
+    clearTimeout(timeout);
   }
 }
```

### 8.3 The final run

Both review regressions first failed on the initial implementation:

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week11-repo/week-11/app

 ✓ src/booking.test.js (20 tests) 5ms
 ❯ src/explain.test.js (11 tests | 2 failed) 17ms
   ✓ E1 F1/F2: touching endpoint stays available 2ms
   ✓ E2 F2: overlap is explained using the actual conflict 0ms
   ✓ E3 F2: a blocked room remains unavailable 0ms
   ✓ E4 F2/F3: reversed valid clock strings explain an invalid interval 1ms
   ✓ E5 F2: a start before the reference time has the past reason 0ms
   ✓ E6 F3: blank label is rejected before the adapter 0ms
   ✓ E7 F3: labels above the length limit are rejected 0ms
   ✓ E8 F4: a never-settling adapter uses the fallback at the timeout 2ms
   ✓ E9 F4: a throwing adapter uses the fallback 0ms
   × V1 F2: an unverified detail with the correct status uses fallback 8ms
     → expected { …(2) } to deeply equal { …(2) }
   × V2 F4: completed adapters leave no scheduled deadline 1ms
     → expected 1 to be +0 // Object.is equality

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/explain.test.js > V1 F2: an unverified detail with the correct status uses fallback
AssertionError: expected { …(2) } to deeply equal { …(2) }

- Expected
+ Received

  {
-   "explanation": "This room is available for the requested time.",
-   "isFallback": true,
+   "explanation": "This room is available because the dean cleared it.",
+   "isFallback": false,
  }

 ❯ src/explain.test.js:77:54
     75|   const input = booking();
     76|   const invented = () => ({ explanation: 'This room is available becau…
     77|   expect(await explainAvailability(input, invented)).toEqual({ ...mock…
       |                                                      ^
     78| });
     79| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/explain.test.js > V2 F4: completed adapters leave no scheduled deadline
AssertionError: expected 1 to be +0 // Object.is equality

- Expected
+ Received

- 0
+ 1

 ❯ src/explain.test.js:84:32
     82|   try {
     83|     await explainAvailability(booking());
     84|     expect(vi.getTimerCount()).toBe(0);
       |                                ^
     85|     await explainAvailability(booking(), () => { throw new Error('simu…
     86|     expect(vi.getTimerCount()).toBe(0);

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯


 Test Files  1 failed | 1 passed (2)
      Tests  2 failed | 29 passed (31)
   Start at  13:24:17
   Duration  387ms (transform 57ms, setup 0ms, collect 84ms, tests 22ms, environment 0ms, prepare 135ms)
```

After both fixes, the full suite passed:

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/week11-repo/week-11/app

 ✓ src/booking.test.js (20 tests) 5ms
 ✓ src/explain.test.js (11 tests) 8ms

 Test Files  2 passed (2)
      Tests  31 passed (31)
   Start at  13:24:19
   Duration  348ms (transform 54ms, setup 0ms, collect 93ms, tests 13ms, environment 0ms, prepare 177ms)
```

### 8.4 Ready for demonstration?

**Ready:** yes

**What remains unresolved:**

<!-- Write below this line -->

The classroom demonstration uses a local mock and a simulated adapter error. Provider-dependent behavior, other browsers, and screen-reader output were not tested. The fallback and standard status are ready for this scope.

## 9. Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| none | The course checker passed all checks. |

## 10. Reflection

<!-- Write your reflection below this line -->

*First-person draft prepared with Codex for student review.*

I used AI to plan the explanation module, its test cases and a review of the diff. The most important issue for me was V1. A sentence can say “available” and still add a claim that the booking checker never made. I verified this with an invented approval, then narrowed accepted output to the exact sentence for the known reason. V2 showed why a fallback timer should be cleared after a quick response. E8 tested the other side of the same behavior by letting the deadline expire. I also checked that the screen kept its original status when the explanation adapter failed. I would demonstrate this locally with the mock, since the tests and screenshots cover that setup.

## 11. Қорғауға арналған қысқа сөз

Бұл практикада Smart Campus сайтына «Explain availability» батырмасын қостым. Бөлменің бос не бос емес екенін бұрынғы ереже анықтайды. Жаңа батырма тек сол шешімнің себебін түсіндіреді. Мысалы, уақыт басқа броньмен қабаттасса, жүйе соны көрсетеді. Түсіндірме беретін модуль істемей қалса, сайт жергілікті мәтінді шығарады, ал негізгі шешім өзгермейді. Тексергенде екі мәселе шықты. Бірі — түсіндірмеге ойдан қосылған дерек кіріп кетуі, екіншісі — жауап келген соң таймердің тоқтамауы. Екеуін де тестпен көрсетіп, түзеттім. Соңында бұрынғы және жаңа тесттердің бәрі, барлығы 31 тест өтті.
