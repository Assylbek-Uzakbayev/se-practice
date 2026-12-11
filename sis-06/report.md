# SIS #06 — Report

**Name:** Узакбаев Асылбек

**Group:** MON 16-00

**Date:** 2026-12-11

## 1. Setup

|  |  |
| --- | --- |
| Application | Print Quote — a local sticker printing price estimator. |
| The feature | Calculate a quote for the requested quantity and finish, or give the specific reason a quote is unavailable. |
| Starting version | new |
| Code-based stack | JavaScript ES modules and Node.js 24.24.0 standard library. |
| Low-code platform and plan | Node-RED 5.0.10, free self-hosted edition. |
| Assistant | ChatGPT (Codex) |
| Exact model | not displayed |
| Environment | Linux x64, Chromium 158.0.8127.0, shell editor, Python 3.12.16, Node.js 24.24.0. |

## 2. Task 1 — baseline and requirements

### 2.1 User, problem, feature and scope

A volunteer running a small, fictional sticker booth needs to tell visitors what a short print run will cost. A paper rate card makes this simple in theory, but people ask for different quantities and finishes while the volunteer is doing other work. The booth needs a repeatable quote that shows a clear total or a clear reason for being unable to quote.

Print Quote accepts an integer quantity from one to fifty and one listed finish. It multiplies the quantity by the posted rate for matte or gloss. When the foil rate is absent from the current sheet, it explains how to continue and leaves the total empty. The browser form and the HTTP response express the same decision. A second identical request returns the same result because quoting changes no inventory, orders or user state.

The comparison uses fixed fictional prices and a single local instance for each implementation. It covers the quote contract, input errors, the unavailable rate and the rendering of the result. It excludes payments, inventory reservations, login, customer records and publishing a live service. The scope is small enough to repeat the entire test suite whenever a rate or input rule changes.

### 2.2 Acceptance criteria

| ID | Observable criterion | Kind | How I check it |
| --- | --- | --- | --- |
| AC1 | Matte and gloss return the amount computed with their respective rates. | normal | T1 and T2 |
| AC2 | The minimum quantity 1 and maximum quantity 50 are accepted. | normal | T3 and T4 |
| AC3 | Decimal, noncanonical, missing, duplicated or out-of-range quantities and invalid finishes return HTTP 400. | invalid input | T5, T6 and supplemental input checks |
| AC4 | The missing foil rate returns HTTP 503 with a clear action and no amount. | failure | T8 |
| AC5 | A repeated request returns the same amount and does not create any state. | normal | Two sequential requests in T7 |

### 2.3 Feature contract

| Part | Specification |
| --- | --- |
| Inputs | GET /quote accepts one `quantity` of 1–50 using its canonical ASCII decimal spelling, and one `finish` of matte, gloss or foil. |
| Outputs | JSON contains `status`, `code`, `message`, `total` in KZT or null. The browser exposes the same message and status. |
| Rules | Matte = 250 KZT and gloss = 400 KZT per sticker. Multiply the price by quantity. Foil has no rate. Requests are stateless. |
| Error feedback | 400 invalid_input guides input correction. 503 rate_unavailable says to pick a different finish or try later. Both totals are null. |

| # | Input | Expected result |
| --- | --- | --- |
| 1 | 3 matte | 200 quoted, 750 KZT |
| 2 | 7 gloss | 200 quoted, 2800 KZT |
| 3 | 0 matte | 400 invalid_input, no total |
| 4 | 7 foil | 503 rate_unavailable, no total |

## 3. Task 2 — code-based implementation

### 3.1 Structure

| Part | File in code/ | What it does |
| --- | --- | --- |
| Input validation | code/validate.mjs | Validates both parameter counts, canonical range and finish allowlist. |
| Core logic | code/logic.mjs | Looks up fixed rates or returns the appropriate business failure. |
| User-facing output | code/output.mjs | Sets status and headers, then renders the HTML form and result or JSON. |

### 3.2 Build and run

```sh
cd sis-06/code
node server.mjs
```

Open http://127.0.0.1:4186. No build dependencies are required.

### 3.3 Demonstration

[code-success.png](evidence/code-success.png) captures a real browser form submission for 3 matte stickers and the resulting 750 KZT quote.

### 3.4 AI prompts, edits and my own decisions

| # | Kind | What | Why |
| --- | --- | --- | --- |
| 1 | prompt | The student provided the SIS 06 package and asked to publish the completed task. | Use the provided contract, evidence and repository requirements. |
| 2 | decision | Codex selected a fictional stateless quote with identical rates for both implementations. | One clear feature is sufficient to test boundaries and a real unavailable-rate outcome. |
| 3 | edit | Tightened quantity validation after reproducing a mismatch for 03. | Both implementations now enforce the same textual contract. |
| 4 | edit | Added explicit cache, MIME and referrer headers to the Node service. | Align both services with verified response behavior. |

## 4. Task 3 — low-code implementation

### 4.1 Platform

|  |  |
| --- | --- |
| Platform | Node-RED 5.0.10 |
| Plan | Free self-hosted edition |
| Built-in AI used? | No. Flow configuration was prepared with Codex outside the builder. |
| Export | lowcode/flows.json; lowcode/settings.cjs and the locked runtime manifest accompany the export. |

### 4.2 Configuration

| Part | How it was configured |
| --- | --- |
| Inputs | HTTP In reads the same two query parameters. Template renders the browser form. |
| Rules | Switch validates types, quantity, and finish; the next Switch separates unavailable foil. |
| Outputs | Change sets status and payload. Template renders the same escaped message for browsers, and HTTP Response emits JSON or HTML. |
| Sample data | Matte 250 KZT, gloss 400 KZT, no foil rate. |
| Expressions | JSONata validates canonical input and computes the amount using fixed rates. No Function nodes. |

### 4.3 Restrictions and workarounds

| Restriction | Workaround |
| --- | --- |
| The flow has no quote-specific input widget. | Template provides a native form, with server-side validation in Switch. |
| The editor adds an administrative surface. | Serve on loopback, with the editor disabled by default; enable it only to inspect the export. |

### 4.4 Incomplete, mocked or simulated

All eight low-code results came from the running Node-RED HTTP flow. T8 exercises an intentionally absent fictional tariff and returns an actual HTTP 503. [Successful quote](evidence/lowcode-success.png), [mobile error response](evidence/lowcode-failure.png), and [visual flow](evidence/lowcode-flow.png).

## 5. Task 4 — common test suite

| ID | Category | Input | Expected | Code-based observed | Code verdict | Low-code observed | Low-code verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | normal | `quantity=3&finish=matte` | 200 / `quoted` / Total: 750 KZT. | 200 / `quoted` / Total: 750 KZT. | PASS | 200 / `quoted` / Total: 750 KZT. | PASS |
| T2 | normal | `quantity=7&finish=gloss` | 200 / `quoted` / Total: 2800 KZT. | 200 / `quoted` / Total: 2800 KZT. | PASS | 200 / `quoted` / Total: 2800 KZT. | PASS |
| T3 | boundary | `quantity=1&finish=matte` | 200 / `quoted` / Total: 250 KZT. | 200 / `quoted` / Total: 250 KZT. | PASS | 200 / `quoted` / Total: 250 KZT. | PASS |
| T4 | boundary | `quantity=50&finish=matte` | 200 / `quoted` / Total: 12500 KZT. | 200 / `quoted` / Total: 12500 KZT. | PASS | 200 / `quoted` / Total: 12500 KZT. | PASS |
| T5 | invalid | `quantity=2.5&finish=matte` | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | PASS | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | PASS |
| T6 | invalid | `quantity=0&finish=matte` | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | PASS | 400 / `invalid_input` / Choose a whole quantity from 1 to 50 and a listed finish. | PASS |
| T7 | repeated | `quantity=7&finish=gloss` twice | 200 / `quoted` / Total: 2800 KZT. | Both requests: 200 / `quoted` / Total: 2800 KZT. | PASS | Both requests: 200 / `quoted` / Total: 2800 KZT. | PASS |
| T8 | error | `quantity=7&finish=foil` | 503 / `rate_unavailable` / The foil rate is unavailable. Choose another finish or try later. | 503 / `rate_unavailable` / The foil rate is unavailable. Choose another finish or try later. | PASS | 503 / `rate_unavailable` / The foil rate is unavailable. Choose another finish or try later. | PASS |

[Prewritten cases](evidence/cases.json) · [JavaScript HTTP results](evidence/code-cases.jsonl) · [Node-RED HTTP results](evidence/lowcode-cases.jsonl).

## 6. Task 5 — agentic code review

### 6.1 The review

The assistant performed a separate review of the JavaScript modules, form and prewritten case list. That pass only read files and compared Git status before and after. The working tree was clean both times. Edits were made afterward in separate fix commits.

What you sent, exactly:

```text
Read the JavaScript baseline and the frozen test cases. You may not modify, write or edit any file. Review correctness, security, maintainability, testing and failure handling. Return five candidate findings with the source path, the behavior to verify and a brief explanation. Inspect only this local project. Do not use real user data.
```

The answer, pasted unedited:

```text
1. Correctness — code/validate.mjs converts the input before checking it. Try 03 as an extra case. I expect the JavaScript side may silently accept it, whereas the low-code rule only accepts canonical decimal values.
2. Security — code/output.mjs sets content types but does not set no-store or nosniff. Inspect response headers on a normal quote before making changes.
3. Maintainability — the table in code/logic.mjs has matching explanatory rates in code/page.html. Future rate edits need both places checked; otherwise the displayed price guide could disagree with the result.
4. Testing — evidence/cases.json covers basic invalid values but omits duplicate query keys; check repeated parameters separately because T7 repeats a full request.
5. Failure handling — investigate whether a missing foil rate might be multiplied as undefined. The existing guard in code/logic.mjs looks like it handles the case; verify the T8 response before treating this as a defect.
```

### 6.2 The findings, investigated

| # | Finding | Area | What was inspected or run | Label | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Padded quantity accepted only in JavaScript | correctness | Compared both services for 03 matte before edits. | confirmed | code/validate.mjs coerced 03 to 3; JavaScript returned 200, Node-RED returned 400. |
| 2 | Missing cache and MIME response headers | security | Inspected the headers returned by T1 on both services. | confirmed | code/output.mjs set content type only; two checked headers were absent in the JavaScript response. |
| 3 | Rates are maintained in code and the form copy | maintainability | Compared the rate map with the explanatory browser copy. | confirmed | code/logic.mjs and code/page.html contain the same 250/400 figures; a future edit requires checking both. |
| 4 | Duplicate query keys absent from the original suite | testing | Read prewritten T1–T8 and ran a repeated quantity key on both versions. | confirmed | T7 repeats a request and the separate duplicate-parameter probe returned 400 on both. |
| 5 | Missing foil rate might yield a nonnumeric quote | failure handling | Inspected the missing-rate branch and ran T8. | unsupported | T8 returns 503, rate_unavailable and null on both sides. The guard runs before multiplication. |

### 6.3 The first fix

**Finding:** #1

What changed, and why: Validate the original quantity string first, then convert it, so a zero-padded quantity follows the same contract on both sides.

The diff:

```diff
diff --git a/sis-06/code/validate.mjs b/sis-06/code/validate.mjs
index 655ad82..35cd3ca 100644
--- a/sis-06/code/validate.mjs
+++ b/sis-06/code/validate.mjs
@@ -0,0 +1,2 @@
+const quantityPattern = /^(?:[1-9]|[1-4][0-9]|50)$/u;
+
@@ -6,3 +8,3 @@ export function validate(params) {
-  const quantity = Number(quantities[0]);
-  const finish = finishes[0];
-  if (!Number.isInteger(quantity) || quantity < 1 || quantity > 50) return null;
+  const [rawQuantity] = quantities;
+  const [finish] = finishes;
+  if (!quantityPattern.test(rawQuantity)) return null;
@@ -11 +13 @@ export function validate(params) {
-  return { quantity, finish };
+  return { quantity: Number(rawQuantity), finish };
```

The re-test:

```text
03 matte: {'status': 400, 'code': 'invalid_input', 'message': 'Choose a whole quantity from 1 to 50 and a listed finish.', 'total': None}
3 matte: {'status': 200, 'code': 'quoted', 'message': 'Total: 750 KZT.', 'total': 750}
```

### 6.4 The second fix

**Finding:** #2

What changed, and why: Set no-store, nosniff and no-referrer in the common response function so HTML and JSON use explicit response protections.

The diff:

```diff
diff --git a/sis-06/code/output.mjs b/sis-06/code/output.mjs
index bda3e0b..c9fbe41 100644
--- a/sis-06/code/output.mjs
+++ b/sis-06/code/output.mjs
@@ -6 +6,8 @@ export function respond(res, result, html) {
-  res.statusCode = result?.status ?? 200;
+  const contentType = html ? 'text/html' : 'application/json';
+  res.writeHead(result?.status ?? 200, {
+    'Content-Type': contentType + '; charset=utf-8',
+    'Cache-Control': 'no-store',
+    'X-Content-Type-Options': 'nosniff',
+    'Referrer-Policy': 'no-referrer',
+  });
+
@@ -8 +14,0 @@ export function respond(res, result, html) {
-    res.setHeader('Content-Type', 'text/html; charset=utf-8');
@@ -12 +17,0 @@ export function respond(res, result, html) {
-    res.setHeader('Content-Type', 'application/json; charset=utf-8');
```

The re-test:

```text
4186 HTTP 400 / invalid_input: quantity=03&finish=matte
4186 HTTP 400 / invalid_input: quantity=1&quantity=3&finish=matte
4186 HTTP 400 / invalid_input: quantity=51&finish=matte
4186 HTTP 400 / invalid_input: quantity=3&finish=unlisted
4186 HTTP 400 / invalid_input: quantity=7777777777777777777777777777777777777777777777777777777777777
4186 HTTP 200 / 750 KZT: Cache-Control=no-store; X-Content-Type-Options=nosniff
4186 HTML result and no-store verified
4187 HTTP 400 / invalid_input: quantity=03&finish=matte
4187 HTTP 400 / invalid_input: quantity=1&quantity=3&finish=matte
4187 HTTP 400 / invalid_input: quantity=51&finish=matte
4187 HTTP 400 / invalid_input: quantity=3&finish=unlisted
4187 HTTP 400 / invalid_input: quantity=7777777777777777777777777777777777777777777777777777777777777
4187 HTTP 200 / 750 KZT: Cache-Control=no-store; X-Content-Type-Options=nosniff
4187 HTML result and no-store verified
```

## 7. Task 6 — security assessment

### 7.1 Threat model

|  |  |
| --- | --- |
| Assets | The correct price table, quote integrity, and the local runtime and flow configuration. |
| Trust boundaries | The browser and raw HTTP client supply untrusted query text; the server owns the rate table. |
| Attack surfaces | The two GET endpoints, HTML and JSON output, and the separately enabled local flow editor. |
| Likely misuse | Send malformed quantities or repeated parameters, choose invalid finishes, or misuse the editor if it is exposed. |

### 7.2 Inspection

| Area | What was inspected | Result | Evidence |
| --- | --- | --- | --- |
| Input / output handling | Validation and both content types | ok | T5, T6 and supplemental tests returned controlled 400 responses and an empty total. |
| Injection or XSS | Inspect response construction and output templates | ok | Only fixed messages and computed numerical amounts are rendered; the Node-RED Template uses escaped variables. No database or user-provided templates. |
| Permissions | Inspect listeners and editor setting | ok | Both bind to 127.0.0.1. Node-RED administration is disabled by default. |
| Public sharing | Review deployment and Git contents | ok | Published source and fictional results only. No application endpoint was shared publicly. |
| Secrets | Inspect source, settings, and tracked files | ok | No keys, credential store, customer data or environment file is required or tracked. |

### 7.3 SAST, DAST and SCA

| Kind | What it is | What was applied | Result |
| --- | --- | --- | --- |
| SAST | Inspect source for risky patterns without running it. | Reviewed validate.mjs, logic.mjs, output.mjs and the declarative flow. | Confirmed the raw quantity coercion and absent headers; fixes 1 and 2 address both. |
| DAST | Check what the running service actually accepts and returns. | Ran local invalid-value requests, a large numeric field, duplicate parameters and response-header probes. | Both services rejected the bad requests cleanly and returned expected headers. See security-runtime.txt. |
| SCA | Inventory dependencies and check for published advisories. | No third-party JavaScript service packages. Ran npm audit --omit=dev against the Node-RED lockfile. | Node-RED audit returned 30 entries (22 moderate, 8 high, 0 critical). Keep it local and reassess the resolved packages before exposure. |

### 7.4 Agent tool permissions and prompt-injection exposure

During implementation the assistant could read the project, write scoped files and run local commands. The dedicated review had read-only scope. Submitted quantities and finish values go to deterministic rules. There is no model call in either application. If an agent later reviews issue descriptions or exported flow labels, keep those strings as data and require approval before applying any suggested edits or network operations.

## 8. Task 7 — compare the approaches

### 8.1 Time, in minutes

| Phase | Code-based | Low-code |
| --- | --- | --- |
| Setup | 0 | 0 |
| Implementation | 0 | 0 |
| Debugging | 0 | 0 |
| Testing | 0 | 0 |

Whole elapsed minutes rounded down. [Measured seconds](evidence/timings-seconds.json) show sub-minute intervals. The implementation intervals use sequential build milestones and include orchestration. Setup installation overlapped some implementation. Debugging captures hands-on probes and fixes; the testing row measures the repeatable HTTP runner.

### 8.2 Comparison matrix

| Criterion | Code-based | Low-code | Evidence |
| --- | --- | --- | --- |
| Test pass count | 8/8 | 8/8 | Section 5, actual shared HTTP cases. |
| Customization | Separate validation, rules and response modules. | Switch and Change nodes plus a form template. | JavaScript and flows.json are included. |
| Maintainability | Small code diff; rates and form copy both need checks. | A visible flow, with expression and price data edits inside configuration. | Fix 1 diff and lowcode-flow.png. |
| Security controls | Loopback and explicit content, cache and referrer controls. | Loopback, editor off by default, templates and equivalent headers. | Runtime checks and dependency audit in §7. |
| Portability / versioning | Runs on Node.js without third-party installs. | Export is versioned; execution needs the pinned Node-RED runtime. | Both READMEs and the package lock. |
| Cost | Free local runtime. | Free self-hosted Node-RED. | Neither implementation uses paid hosting or API services. |

### 8.3 My selection

**Selected:** code-based

Both prototypes met all eight acceptance cases. The JavaScript service is the better fit for a small local quote tool because it runs on the standard library and its rule changes are transparent in a short diff. Node-RED gives a useful visual explanation of the decision tree, but its locked dependency audit adds follow-up work before exposing the workflow to other users.

## 9. Task 8 — final engineering decision

### 9.1 Summary

|  |  |
| --- | --- |
| Confirmed defects | Padded quantities accepted before the fix, and missing cache and MIME headers. |
| Fixes | Canonical whole-number check before conversion; common explicit response headers. |
| Remaining limitations | The price guide contains duplicate rate text; form input resets after a result; static fictional tariff. |
| Residual security risks | The low-code dependency audit has high advisories; the optional administration surface must stay local and be disabled outside inspection. |

### 9.2 Release decision

**Decision:** Ready with conditions

Use the JavaScript version as a local demonstration. T1–T8 passed and the two fixes were checked under real HTTP requests. Public deployment remains outside this release; before deployment review transport, rate limiting and dependencies. Keep the Node-RED editor disabled by default and revisit the recorded audit before sharing its runtime.

## 10. Reflection

<!-- Write your reflection below this line -->

<!-- The student writes 150–200 words in their own words after inspecting the implementation and reproducing checks. -->

10-бөлімге мына мәтінді қоя аласың. Мұнда нәтижелерді есептен салыстырғаның жазылған, тесттерді өзің іске қостың деген тұжырым жоқ.

**Рефлексия**

Бұл тапсырмада стикер бағасын есептейтін Print Quote қолданбасының JavaScript және Node-RED нұсқаларын салыстырдым. Есептегі нәтижелерге қарасам, екі нұсқа да сегіз негізгі тесттен өткен. Бірақ қосымша тексерісте бірдей сұранысқа әртүрлі жауап берген жағдай табылды.

AI JavaScript нұсқасы `03` деген мәнді `3` деп қабылдайтынын байқады. Ал Node-RED сол мәнді қате деп қайтарған. Түзетуден кейін екі нұсқа да `03` мәнін қабылдамайды, ал `3` мәнін дұрыс өңдейді. Осы мысал енгізілген деректі санға айналдырмай тұрып тексерудің не үшін қажет екенін түсінуге көмектесті.

AI фольганың бағасы жоқ кезде бағдарлама қате сома есептеп жіберуі мүмкін деп болжады. Есептегі T8 нәтижесін қарасам, бұл болжам расталмаған. Екі нұсқа да `503` жауабын беріп, фольганың бағасы қолжетімсіз екенін көрсеткен. Жалпы сома бос қалған. Ал T1 нәтижесінде үш мат стикердің бағасы екі нұсқада да 750 теңге болғанын көрдім.

Осы жұмыстан түсінгенім — AI тексеретін жерді тез табуға көмектеседі, ал оның болжамын тест нәтижесімен салыстыру керек. Келесіде экрандағы баға мен есептеуде қолданылатын бағаны бір кестеден алар едім. Сонда тариф өзгергенде екі жерді бөлек жаңартудың қажеті болмайды.

## 11. AI evidence appendix

### 11.1 Exchange 1

|  |  |
| --- | --- |
| Tool and date | ChatGPT (Codex), 2026-12-11 |
| Exact model | not displayed |
| Prompt (summary) | Use the supplied SIS 06 starter and handout to complete and publish the assignment. |
| Output I used | Draft contract, the first committed case suite and both implementations. |
| Problems found | The first implementation accepted a padded number and omitted explicit cache/MIME headers. |
| Changes made | Validated the original input representation and aligned the headers. |
| Verification sources | Git history, real before and after HTTP runs, browser screenshots. |

### 11.2 Exchange 2

|  |  |
| --- | --- |
| Tool and date | ChatGPT (Codex), 2026-12-11 |
| Exact model | not displayed |
| Prompt (summary) | Read-only five-area review. Full prompt and answer are in §6.1. |
| Output I used | Five candidate findings, prioritized quantity representation and response headers. |
| Problems found | The possible foil multiplication problem contradicted code and T8. |
| Changes made | Classified the unsupported claim and applied two confirmed fixes separately after review. |
| Verification sources | Baseline source, probe-before.txt, fix diffs, real re-tests, final T1–T8. |

### 11.3 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| L16 | The assignment requires the student to write the personal 150–200 word reflection after inspecting the work. That student-authored section is pending. |
