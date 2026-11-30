# Week 08 — Lab report

**Name:** Uzakbayev Assylbek  
**Group:** Pending student entry  
**Date:** 2026-11-30

### 1. Defect

| Item | Value |
| --- | --- |
| Assistant I debugged with (tool) | ChatGPT signed-out default |
| Exact model | not displayed |
| Where the skill was installed | Prompt-only simulation in a fresh ChatGPT chat |
| Where I ran the tests | Linux workspace terminal |
| Vitest version | 3.2.4 |
| Language of my booking module | js |

There was no submitted Week 07 project. The baseline uses the Smart Campus React app from Week 06, with a new pure booking module and a reconstructed 17-test suite. The baseline run below tests this reconstruction. Codex prepared the implementation, runs and technical analysis. Student-authored hypotheses and the personal conclusion are pending review.

### 2. Evidence

### 2.1 My Week 07 suite on my own code

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ✓ src/booking.test.js (17 tests) 5ms

 Test Files  1 passed (1)
      Tests  17 passed (17)
   Start at  12:04:20
   Duration  316ms (transform 34ms, setup 0ms, collect 24ms, tests 5ms, environment 0ms, prepare 82ms)
```

### 2.2 The same suite on the provided canBook

The supplied JavaScript function was copied verbatim. The three failures all reach the incorrect overlap guard, including AC5, which stops at its first assertion.

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ❯ src/booking.test.js (17 tests | 3 failed) 13ms
   × T01 allows a request touching the end of a booking 9ms
     → expected false to be true // Object.is equality
   ✓ T02 rejects equal start and end 0ms
   ✓ T03 rejects a reversed interval 0ms
   ✓ T04 rejects a start in the past 0ms
   ✓ T05 rejects a start at the current time 0ms
   ✓ T06 allows the full 120 minutes 0ms
   ✓ T07 rejects 121 minutes 0ms
   × T08 allows a request touching the start of a booking 1ms
     → expected false to be true // Object.is equality
   ✓ T09 rejects overlap at the start of a booking 0ms
   ✓ T10 rejects overlap at the end of a booking 0ms
   ✓ T11 rejects a request contained within a booking 0ms
   ✓ T12 rejects a request containing a booking 0ms
   ✓ T13 rejects a blocked room even with a free interval 0ms
   ✓ T14 allows a free request with an empty schedule 0ms
   ✓ X1 permits midnight as the end-of-day boundary 0ms
   ✓ X2 rejects an end beyond the end-of-day boundary 0ms
   × AC5 an available request does not change existing bookings 1ms
     → expected false to be true // Object.is equality

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 3 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/booking.test.js > T01 allows a request touching the end of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:16:54
     14| 
     15| test('T01 allows a request touching the end of a booking', () => {
     16|   expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
       |                                                      ^
     17| });
     18| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/3]⎯

 FAIL  src/booking.test.js > T08 allows a request touching the start of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:44:54
     42| 
     43| test('T08 allows a request touching the start of a booking', () => {
     44|   expect(canBook(request({ start: 560, end: 600 }))).toBe(true);
       |                                                      ^
     45| });
     46| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/3]⎯

 FAIL  src/booking.test.js > AC5 an available request does not change existing bookings
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:82:26
     80|   const input = request({ start: 660, end: 720 });
     81|   const before = structuredClone(input.bookings);
     82|   expect(canBook(input)).toBe(true);
       |                          ^
     83|   expect(input.bookings).toEqual(before);
     84| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/3]⎯


 Test Files  1 failed (1)
      Tests  3 failed | 14 passed (17)
   Start at  12:04:38
   Duration  425ms (transform 25ms, setup 0ms, collect 19ms, tests 13ms, environment 0ms, prepare 91ms)
```

### 2.3 One failing test per bug

BUG-A checks a request with touching bookings on both sides. BUG-B uses a free slot without endpoint contact so its assertion detects the mutation independently.

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ❯ src/booking.test.js (19 tests | 5 failed) 17ms
   × T01 allows a request touching the end of a booking 9ms
     → expected false to be true // Object.is equality
   ✓ T02 rejects equal start and end 0ms
   ✓ T03 rejects a reversed interval 0ms
   ✓ T04 rejects a start in the past 0ms
   ✓ T05 rejects a start at the current time 0ms
   ✓ T06 allows the full 120 minutes 0ms
   ✓ T07 rejects 121 minutes 0ms
   × T08 allows a request touching the start of a booking 1ms
     → expected false to be true // Object.is equality
   ✓ T09 rejects overlap at the start of a booking 0ms
   ✓ T10 rejects overlap at the end of a booking 0ms
   ✓ T11 rejects a request contained within a booking 0ms
   ✓ T12 rejects a request containing a booking 0ms
   ✓ T13 rejects a blocked room even with a free interval 0ms
   ✓ T14 allows a free request with an empty schedule 0ms
   ✓ X1 permits midnight as the end-of-day boundary 0ms
   ✓ X2 rejects an end beyond the end-of-day boundary 0ms
   × AC5 an available request does not change existing bookings 1ms
     → expected false to be true // Object.is equality
   × BUG-A allows a slot touching bookings on both sides 0ms
     → expected false to be true // Object.is equality
   × BUG-B checking a free non-touching slot leaves bookings unchanged 3ms
     → expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 5 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/booking.test.js > T01 allows a request touching the end of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:16:54
     14| 
     15| test('T01 allows a request touching the end of a booking', () => {
     16|   expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
       |                                                      ^
     17| });
     18| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/5]⎯

 FAIL  src/booking.test.js > T08 allows a request touching the start of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:44:54
     42| 
     43| test('T08 allows a request touching the start of a booking', () => {
     44|   expect(canBook(request({ start: 560, end: 600 }))).toBe(true);
       |                                                      ^
     45| });
     46| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/5]⎯

 FAIL  src/booking.test.js > AC5 an available request does not change existing bookings
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:82:26
     80|   const input = request({ start: 660, end: 720 });
     81|   const before = structuredClone(input.bookings);
     82|   expect(canBook(input)).toBe(true);
       |                          ^
     83|   expect(input.bookings).toEqual(before);
     84| });

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[3/5]⎯

 FAIL  src/booking.test.js > BUG-A allows a slot touching bookings on both sides
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:92:26
     90|     bookings: [{ start: 600, end: 660 }, { start: 720, end: 780 }],
     91|   });
     92|   expect(canBook(input)).toBe(true);
       |                          ^
     93| });
     94| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[4/5]⎯

 FAIL  src/booking.test.js > BUG-B checking a free non-touching slot leaves bookings unchanged
AssertionError: expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]

- Expected
+ Received

  [
    {
      "end": 660,
      "start": 600,
    },
+   {
+     "end": 780,
+     "start": 720,
+   },
  ]

 ❯ src/booking.test.js:100:20
     98|   const before = structuredClone(bookings);
     99|   expect(canBook(input)).toBe(true);
    100|   expect(bookings).toEqual(before);
       |                    ^
    101| });
    102| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[5/5]⎯


 Test Files  1 failed (1)
      Tests  5 failed | 14 passed (19)
   Start at  12:04:39
   Duration  398ms (transform 34ms, setup 0ms, collect 29ms, tests 17ms, environment 0ms, prepare 69ms)
```

### 3. Root cause

Technical hypotheses were recorded before either diagnostic chat. They were prepared by Codex.

| Defect | Test ID | Input | Expected | Actual | Suspected cause (line and why) |
| --- | --- | --- | --- | --- | --- |
| BUG-A | T01, T08, BUG-A | 660–720 with bookings 600–660 and 720–780 | true | false | Both comparisons in the overlap guard include equality. Touching either side can trigger the early return. |
| BUG-B | BUG-B | 720–780 with booking 600–660 | true and original bookings only | true and an appended 720–780 object | The success path calls bookings.push on the caller's array. The separate free interval passes the overlap guard and reaches this line. |

### 4. Minimal fix

| Check | yes / no |
| --- | --- |
| The file is plain UTF-8 text, named exactly SKILL.md | yes |
| Both YAML delimiters are exactly three hyphens | yes |
| The name is lowercase with hyphens and the description says when to use it | yes |
| The file was inspected for passwords, API keys and private student data | yes |

```text
Archive:  bug-detector.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
      570  2026-11-30 12:04   bug-detector/SKILL.md
---------                     -------
      570                     1 file
```

<!-- Write below this line -->

The signed-out ChatGPT session did not expose skill installation. The prompt-only simulation started in a fresh chat with the supplied procedure, and ChatGPT acknowledged it before receiving the diagnostic input. The [simulation screenshot](evidence/install.png) shows the procedure and the acknowledgment. Codex transcribed the deck text and built the ZIP.

### 5. Regression tests

Fresh ChatGPT conversation using the plain prompt. The [original response](evidence/plain-answer.md) preserves the copied Markdown. In the report excerpt, inner code fences are shown as indentation.

```text
Find the root cause of the failed room-booking test. Propose minimal patch and regression test. Do not edit code.

AC1 Reject start ≥ end and requests in the past.
AC2 Enforce the maximum allowed duration (120 minutes).
AC3 Reject a blocked room.
AC4 Reject overlaps; allow bookings that only touch at endpoints.
AC5 Return Available / Unavailable without changing booking data.
AC6 Preserve clear UI feedback on desktop and mobile.

Fixture for T01: now = 540, blocked = false, bookings = [{ start: 600, end: 660 }].

 FAIL  src/booking.test.js > T01 allows a request touching the end of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:16:54
     14| 
     15| test('T01 allows a request touching the end of a booking', () => {
     16|   expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
       |                                                      ^
     17| });
     18| 

export function canBook({ start, end, now, blocked, bookings }) {
  if (!(0 <= start && start < end && end <= 1440)) return false;
  if (!(start > now)) return false;
  if (end - start > 120) return false;
  if (blocked) return false;
  for (const b of bookings) {
    if (start <= b.end && end >= b.start) return false;
  }
  // keep the room's list current with the slot that was just found free
  bookings.push({ start, end });
  return true;
}
```

```text
    ## Root cause

    The failure is caused by an incorrect overlap condition in the booking loop.

    Current implementation:

    js

        if (start <= b.end && end >= b.start) return false;

    This treats bookings that touch at an endpoint as overlapping.

    For T01:

    | Value | Time |
    | --- | --- |
    | Existing booking start | 600 |
    | Existing booking end | 660 |
    | Requested start | 660 |
    | Requested end | 720 |

    The existing booking ends exactly when the requested booking starts. There is no overlap, so the request should be accepted.

    However, `start <= b.end` evaluates to `660 <= 660`, which is `true`. Consequently, the function incorrectly rejects the request.

    ## Minimal patch

    Change the overlap condition to use strict inequalities:

    diff

        - if (start <= b.end && end >= b.start) return false;
        + if (start < b.end && end > b.start) return false;

    This allows endpoint-touching bookings while continuing to reject genuine overlaps.

    Additional issue discovered: The function also mutates `bookings` by calling `bookings.push()`. This violates AC5, which requires availability checks not to change booking data.

    Remove that mutation as well.

    The minimal corrected function is:

    js

        export function canBook({ start, end, now, blocked, bookings }) {
          if (!(0 <= start && start < end && end <= 1440)) return false;
          if (!(start > now)) return false;
          if (end - start > 120) return false;
          if (blocked) return false;

          for (const b of bookings) {
            if (start < b.end && end > b.start) return false;
          }

          return true;
        }

    ## Regression tests

    Add the following tests to `src/booking.test.js`.

    js

        test('T01 allows a request touching the end of a booking', () => {
          expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
        });

        test('rejects a request overlapping an existing booking', () => {
          expect(canBook(request({ start: 650, end: 710 }))).toBe(false);
        });

        test('allows a request touching the start of a booking', () => {
          expect(canBook(request({ start: 480, end: 600 }))).toBe(true);
        });

        test('does not mutate bookings when checking availability', () => {
          const bookings = [{ start: 600, end: 660 }];
          const original = structuredClone(bookings);

          canBook({ ...request({ start: 660, end: 720 }), bookings });

          expect(bookings).toEqual(original);
        });

    ## AC1–AC6 verification

    | Criterion | Current implementation | After patch |
    | --- | --- | --- |
    | AC1: Invalid/past times | Pass | Pass |
    | AC2: Maximum 120 minutes | Pass | Pass |
    | AC3: Blocked room | Pass | Pass |
    | AC4: Overlap and endpoints | Fail | Pass |
    | AC5: No booking mutation | Fail | Pass |
    | AC6: Desktop/mobile feedback | Requires UI verification | Unchanged |

    ## Recommended additional regression coverage

    Test the boundary conditions explicitly:

    - Start equals end → rejected.
    - Start is in the past → rejected.
    - Duration exactly 120 minutes → accepted if otherwise valid.
    - Duration 121 minutes → rejected.
    - Blocked room → rejected.
    - Request entirely inside an existing booking → rejected.
    - Request entirely contains an existing booking → rejected.
    - Request touches either endpoint → accepted.
    - Availability checks leave the original bookings array unchanged.

    One important distinction: `canBook()` should be a pure availability check. If actually creating a booking is required, that should happen in a separate operation after availability has been confirmed.

    ## Conclusion

    There are two independent defects:

    1. Primary T01 failure: Inclusive overlap comparisons incorrectly reject endpoint-touching bookings.
    2. AC5 violation: `bookings.push()` changes booking data during an availability check.

    The two-line logical correction (strict overlap comparisons and removal of the mutation) fixes both without changing the existing validation rules or UI.

    No code has been edited.
```

## 6. Task 5 — with the skill

A separate ChatGPT conversation received the debugging procedure first, then the identical diagnostic input with the skill question. The [original response](evidence/skill-answer.md) preserves the copied Markdown.

```text
Use the bug-detector skill to diagnose the failed room-booking test.

AC1 Reject start ≥ end and requests in the past.
AC2 Enforce the maximum allowed duration (120 minutes).
AC3 Reject a blocked room.
AC4 Reject overlaps; allow bookings that only touch at endpoints.
AC5 Return Available / Unavailable without changing booking data.
AC6 Preserve clear UI feedback on desktop and mobile.

Fixture for T01: now = 540, blocked = false, bookings = [{ start: 600, end: 660 }].

 FAIL  src/booking.test.js > T01 allows a request touching the end of a booking
AssertionError: expected false to be true // Object.is equality

- Expected
+ Received

- true
+ false

 ❯ src/booking.test.js:16:54
     14| 
     15| test('T01 allows a request touching the end of a booking', () => {
     16|   expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
       |                                                      ^
     17| });
     18| 

export function canBook({ start, end, now, blocked, bookings }) {
  if (!(0 <= start && start < end && end <= 1440)) return false;
  if (!(start > now)) return false;
  if (end - start > 120) return false;
  if (blocked) return false;
  for (const b of bookings) {
    if (start <= b.end && end >= b.start) return false;
  }
  // keep the room's list current with the slot that was just found free
  bookings.push({ start, end });
  return true;
}
```

```text
    ## Bug diagnosis — T01

    Confirmed defect Endpoint overlap condition incorrectly rejects valid bookings.

    ### 1. Defect

    T01 fails because a booking that starts exactly when an existing booking ends is treated as an overlap.

    - Existing booking: 600–660
    - Requested booking: 660–720
    - Expected: `true`
    - Actual: `false`

    ### 2. Evidence

    The failing code is:

    javascript

        for (const b of bookings) {
          if (start <= b.end && end >= b.start) return false;
        }

    With the fixture:

    javascript

        start = 660
        end = 720
        b.start = 600
        b.end = 660

    The condition evaluates as:

    javascript

        660 <= 660 && 720 >= 600
        true && true
        true

    Consequently, `canBook()` incorrectly rejects the request.

    ### 3. Root cause

    Confirmed: The overlap condition uses inclusive comparisons (`<=` and `>=`).

    This treats endpoint contact as an overlap, contrary to AC4.

    Two bookings overlap only when:

    $$
    start < b.end \quad \land \quad end > b.start
    $$

    Equality at either endpoint must be allowed.

    ### 4. Minimal fix

    Replace:

    javascript

        if (start <= b.end && end >= b.start) return false;

    With:

    javascript

        if (start < b.end && end > b.start) return false;

    This corrects endpoint handling without changing the other validation rules.

    Additional observations:

    There is another confirmed design issue:

    javascript

        bookings.push({ start, end });

    This mutates booking data during an availability check.

    That violates AC5, which requires returning Available / Unavailable without changing booking data.

    The mutation should be removed from `canBook()`. Actual booking creation should be handled separately.

    ### 5. Regression tests

    | Test case | Expected result |
    | --- | --- |
    | Request 660–720 | `true` |
    | Request 540–600 | `true` if other criteria pass |
    | Request 659–700 | `false` |
    | Request 600–660 | `false` |
    | Request 620–640 | `false` |
    | Availability check leaves bookings unchanged | `true` |

    Suggested regression tests:

    javascript

        test('allows a request touching the end of a booking', () => {
          expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
        });

        test('rejects a genuine overlap', () => {
          expect(canBook(request({ start: 659, end: 700 }))).toBe(false);
        });

        test('does not mutate bookings', () => {
          const bookings = [{ start: 600, end: 660 }];
          const original = structuredClone(bookings);

          canBook({
            start: 660,
            end: 720,
            now: 540,
            blocked: false,
            bookings
          });

          expect(bookings).toEqual(original);
        });

    ### Final findings

    | Acceptance criterion | Status |
    | --- | --- |
    | AC1 — Invalid and past requests | No defect identified from supplied evidence |
    | AC2 — Maximum 120 minutes | No defect identified |
    | AC3 — Blocked room | No defect identified |
    | AC4 — Endpoint overlap | Failed |
    | AC5 — No booking-data mutation | Failed |
    | AC6 — Desktop/mobile feedback | Not verifiable from supplied code |

    Conclusion: T01 fails because the overlap check uses inclusive boundary comparisons. There is also an independent booking-data mutation defect. Both should be corrected and covered by regression tests before considering the booking availability logic compliant.
```

Skill invocation shown by the environment? **No.** The procedure was supplied as a prompt.

## 7. Comparison — judged against the actual code

| Criterion | No skill | With skill |
| --- | --- | --- |
| Correct root cause | Found both the inclusive overlap comparisons and the array append. | Found both and showed that both operands of the guard evaluate to true for T01. |
| Reproducible test | T01 and the genuine-overlap example work. The 480–600 example is in the past when now is 540. The proposed mutation test can pass before the fix. | T01 and the 659–700 overlap example work. The 540–600 suggestion requires a different clock, as the answer qualifies. Its mutation test can also pass before the fix. |
| Minimal proposed patch | Proposed strict operators and removing the append. | Proposed the same two edits. |
| Unsupported claims | AC1–AC5 status labels were predictions beyond T01. The prompt supplied no browser result for AC6. | Clearly identified AC6 as unverified. The append is visible in the code, and the separate BUG-B test supplies the execution evidence. |
| Clarity of explanation | The fixture table and diff made the change easy to follow. | The numbered procedure made the trace and evidence easier to review. |

Both answers found **BUG-A and BUG-B**. The procedure improved organization. Detection and proposed repair were the same in this comparison.

## 8. Task 6 — repair and regression

### 8.1 The BUG-A patch

```diff
diff --git a/week-08/app/src/booking.js b/week-08/app/src/booking.js
index c1c8911..55c6550 100644
--- a/week-08/app/src/booking.js
+++ b/week-08/app/src/booking.js
@@ -4,7 +4,7 @@ export function canBook({ start, end, now, blocked, bookings }) {
   if (end - start > 120) return false;
   if (blocked) return false;
   for (const b of bookings) {
-    if (start <= b.end && end >= b.start) return false;
+    if (start < b.end && end > b.start) return false;
   }
   // keep the room's list current with the slot that was just found free
   bookings.push({ start, end });
```

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ✓ src/booking.test.js (19 tests | 18 skipped) 2ms

 Test Files  1 passed (1)
      Tests  1 passed | 18 skipped (19)
   Start at  12:06:39
   Duration  353ms (transform 31ms, setup 0ms, collect 20ms, tests 2ms, environment 0ms, prepare 75ms)
```

The full suite still exposes BUG-B. AC5 now reaches the array comparison and fails on the append.

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ❯ src/booking.test.js (19 tests | 2 failed) 13ms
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
   × AC5 an available request does not change existing bookings 9ms
     → expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]
   ✓ BUG-A allows a slot touching bookings on both sides 0ms
   × BUG-B checking a free non-touching slot leaves bookings unchanged 1ms
     → expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]

⎯⎯⎯⎯⎯⎯⎯ Failed Tests 2 ⎯⎯⎯⎯⎯⎯⎯

 FAIL  src/booking.test.js > AC5 an available request does not change existing bookings
AssertionError: expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]

- Expected
+ Received

  [
    {
      "end": 660,
      "start": 600,
    },
+   {
+     "end": 720,
+     "start": 660,
+   },
  ]

 ❯ src/booking.test.js:83:26
     81|   const before = structuredClone(input.bookings);
     82|   expect(canBook(input)).toBe(true);
     83|   expect(input.bookings).toEqual(before);
       |                          ^
     84| });
     85| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/2]⎯

 FAIL  src/booking.test.js > BUG-B checking a free non-touching slot leaves bookings unchanged
AssertionError: expected [ { start: 600, end: 660 }, …(1) ] to deeply equal [ { start: 600, end: 660 } ]

- Expected
+ Received

  [
    {
      "end": 660,
      "start": 600,
    },
+   {
+     "end": 780,
+     "start": 720,
+   },
  ]

 ❯ src/booking.test.js:100:20
     98|   const before = structuredClone(bookings);
     99|   expect(canBook(input)).toBe(true);
    100|   expect(bookings).toEqual(before);
       |                    ^
    101| });
    102| 

⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[2/2]⎯


 Test Files  1 failed (1)
      Tests  2 failed | 17 passed (19)
   Start at  12:06:40
   Duration  385ms (transform 28ms, setup 0ms, collect 25ms, tests 13ms, environment 0ms, prepare 67ms)
```

### 8.2 The BUG-B patch and the final run

```diff
diff --git a/week-08/app/src/booking.js b/week-08/app/src/booking.js
index 55c6550..607b6c3 100644
--- a/week-08/app/src/booking.js
+++ b/week-08/app/src/booking.js
@@ -6,7 +6,5 @@ export function canBook({ start, end, now, blocked, bookings }) {
   for (const b of bookings) {
     if (start < b.end && end > b.start) return false;
   }
-  // keep the room's list current with the slot that was just found free
-  bookings.push({ start, end });
   return true;
 }
```

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ✓ src/booking.test.js (19 tests | 18 skipped) 3ms

 Test Files  1 passed (1)
      Tests  1 passed | 18 skipped (19)
   Start at  12:06:41
   Duration  337ms (transform 28ms, setup 0ms, collect 21ms, tests 3ms, environment 0ms, prepare 77ms)
```

```text

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/project/week-08/app

 ✓ src/booking.test.js (19 tests) 6ms

 Test Files  1 passed (1)
      Tests  19 passed (19)
   Start at  12:06:42
   Duration  370ms (transform 26ms, setup 0ms, collect 20ms, tests 6ms, environment 0ms, prepare 77ms)
```

Production build and browser checks (AC6):

```text
1280px: availability, repeated check, overlap, blocked room and reset passed
390px: availability, repeated check, overlap, blocked room and reset passed
```

## 9. What still fails, and what AI-assisted debugging cannot do

### 9.1 Checks I am keeping as FAIL or ERROR

| Check | Why it stays |
| --- | --- |
| none | All supplied debugging checks passed. |

### 9.2 One limitation of AI-assisted debugging

Both chats proposed comparing the bookings array after a touching request without asserting that the request was accepted. With the original overlap guard, that request returns early, so the proposed check can pass even when the success path still appends a booking. The isolated BUG-B test uses a non-touching interval and asserts availability before comparing the array.

## 10. Conclusion (80–150 words)

**Technical draft for student review**

In this comparison, the procedure made the T01 trace easier to review, while both answers identified the inclusive overlap check and the booking-array append. Both proposed mutation tests that could pass on the original code because rejection happens before the append, so the split regression cases were more reliable for checking the two bugs independently. The final suite showed that touching endpoints are allowed, overlap cases are still rejected, and a valid check leaves the tested booking data unchanged. Its fixed fixtures cover selected boundaries and outcomes, while visual feedback and interactions need separate verification.
