# Week 07 — Lab report

**Name:** Uzakbayev Assylbek

## 1. Setup

| Item | Value |
| --- | --- |
| Project I continue | Week 06 Smart Campus original export |
| Assistant | ChatGPT (Codex) |
| Exact model | not displayed |
| Where I ran the tests | GitHub Actions, Ubuntu and Node.js 22 |
| Test command | `npx vitest run` from `week-07/app` |
| Vitest version | 3.2.4 |

## 2. Task 1 — baseline and the booking function

| Before extraction | Location |
| --- | --- |
| Decision | `src/checker.js`, called by `src/App.jsx` |
| Time conversion | `src/timeUtils.js` and `src/App.jsx` |
| Feedback | `src/App.jsx`, with validation reasons from the checker |
| Booking data and current time | `src/data.js` and the demo clock in `src/App.jsx` |

I moved the boolean decision to `src/booking.js` and made the room form call that same function. The form still converts the hours and minutes to minute values and shows the existing validation reasons. I set the demonstration clock to 09:00 and moved the first example booking to 10:00–11:00 so the worksheet's UI scenarios can use the prescribed fixture. The booking rules remain strictly future, at most 120 minutes, unblocked and free of overlaps.

## 3. Task 2 — the test plan

The fixture uses `now = 540`, an unblocked room and a booking at 600–660. Each test builds its own input. The expected results below come from the acceptance criteria.

| ID | Candidate / changed input | Expected | AC | Reason (in your words) |
| --- | --- | --- | --- | --- |
| T01 | 660–720 | true | AC4 | The candidate starts as the existing booking ends, so they share no booked minutes. |
| T02 | 540–570 | false | AC1 | Starting at the supplied time is outside the strictly future range. |
| T03 | 720–720 | false | AC1 | Equal endpoints leave zero minutes to book. |
| T04 | 750–720 | false | AC1 | The start is later than the end, reversing the proposed interval. |
| T05 | 1380–1441 | false | AC1 | The end falls a minute after the permitted day boundary. |
| T06 | 720–840 | true | AC2 | Exactly 120 minutes is inside the inclusive duration limit. |
| T07 | 720–841 | false | AC2 | The duration is 121 minutes, one minute above the limit. |
| T08 | 570–600 | true | AC4 | The candidate ends as the existing booking begins, with no shared minutes. |
| T09 | 630–690 | false | AC4 | The candidate includes minutes from 630 through the end of the existing booking. |
| T10 | 570–690 | false | AC4 | The candidate surrounds the existing booking and shares every minute in it. |
| T11 | 615–645 | false | AC4 | The whole candidate sits inside the existing booking. |
| T12 | 600–660 | false | AC4 | The intervals are identical and overlap throughout. |
| T13 | 660–720 · blocked = true | false | AC3 | A blocked room remains unavailable even when the interval would otherwise be free. |
| T14 | 630–690 · bookings = [] | true | AC4 | With the schedule empty, there is no booking to overlap. |
| X1 | 1380–1440 | true | AC1 | A one-hour request can end at exactly midnight, the permitted upper boundary. |
| X2 | 660–720 · bookings = 600–660 and 720–780 | true | AC4 | The candidate occupies the gap between two bookings and touches both endpoints without sharing minutes. |
| AC5 | 720–780 with the default booking | true and bookings unchanged | AC5 | Reaching the success path makes an accidental change to the input visible. |

## 4. Task 3 — the generation prompt and the first suite

The prompt text below was prepared in the current Codex conversation. A separate fresh chat was unavailable.

```text
Generate tests for the existing booking function using Vitest. Use AC1–AC6 and the reviewed case table below.

Import the real function used by the page. Keep its code unchanged. Use fixed time and fresh fixtures. Assert exact decisions and unchanged booking data.

Return the test file, run command, and AC mapping. Flag unclear requirements. We will run the tests ourselves.

AC1: Accept a candidate interval only when 0 ≤ start < end ≤ 1440 and start is after the supplied current time.
AC2: Reject a booking longer than 120 minutes.
AC3: Reject the request when the selected room is blocked.
AC4: Reject any interval that overlaps an existing booking; touching endpoints are allowed.
AC5: Show a clear Available / Unavailable decision without changing the existing booking data.
AC6: The page remains usable at desktop and narrow/mobile width and gives understandable validation feedback.

| ID | Candidate / changed input | Expected | AC | Reason (in your words) |
| --- | --- | --- | --- | --- |
| T01 | 660–720 | true | AC4 | The candidate starts as the existing booking ends, so they share no booked minutes. |
| T02 | 540–570 | false | AC1 | Starting at the supplied time is outside the strictly future range. |
| T03 | 720–720 | false | AC1 | Equal endpoints leave zero minutes to book. |
| T04 | 750–720 | false | AC1 | The start is later than the end, reversing the proposed interval. |
| T05 | 1380–1441 | false | AC1 | The end falls a minute after the permitted day boundary. |
| T06 | 720–840 | true | AC2 | Exactly 120 minutes is inside the inclusive duration limit. |
| T07 | 720–841 | false | AC2 | The duration is 121 minutes, one minute above the limit. |
| T08 | 570–600 | true | AC4 | The candidate ends as the existing booking begins, with no shared minutes. |
| T09 | 630–690 | false | AC4 | The candidate includes minutes from 630 through the end of the existing booking. |
| T10 | 570–690 | false | AC4 | The candidate surrounds the existing booking and shares every minute in it. |
| T11 | 615–645 | false | AC4 | The whole candidate sits inside the existing booking. |
| T12 | 600–660 | false | AC4 | The intervals are identical and overlap throughout. |
| T13 | 660–720 · blocked = true | false | AC3 | A blocked room remains unavailable even when the interval would otherwise be free. |
| T14 | 630–690 · bookings = [] | true | AC4 | With the schedule empty, there is no booking to overlap. |
| X1 | 1380–1440 | true | AC1 | A one-hour request can end at exactly midnight, the permitted upper boundary. |
| X2 | 660–720 · bookings = 600–660 and 720–780 | true | AC4 | The candidate occupies the gap between two bookings and touches both endpoints without sharing minutes. |
| AC5 | 720–780 with the default booking | true and bookings unchanged | AC5 | Reaching the success path makes an accidental change to the input visible. |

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
```

Run command for the generated suite: `npx vitest run`. See [the preserved first suite](suites/first/booking.test.js). AC1 covers order and time boundaries, AC2 the duration limit, AC3 a blocked room, AC4 overlap and empty schedules, and AC5 the booking data. AC6 needs the browser. The rules leave reversed existing bookings unspecified.

```text
import { expect, test } from 'vitest';
import { canBook } from './booking';

function request(start, end, overrides = {}) {
  return {
    start,
    end,
    now: 540,
    blocked: false,
    bookings: [{ start: 600, end: 660 }],
    ...overrides,
  };
}

test('T01 AC4 allows a request immediately after a booking', () => {
  expect(canBook(request(660, 720))).toBe(true);
});

test('T02 AC1 rejects a request that starts now', () => {
  expect(canBook(request(540, 570))).toBe(false);
});

test('T03 AC1 rejects a zero-length request', () => {
  expect(canBook(request(720, 720))).toBe(false);
});

test('T04 AC1 rejects a reversed request', () => {
  expect(canBook(request(750, 720))).toBe(false);
});

test('T05 AC1 rejects an end beyond midnight', () => {
  expect(canBook(request(1380, 1441))).toBe(false);
});

test('T06 AC2 allows exactly 120 minutes', () => {
  expect(canBook(request(720, 840))).toBe(true);
});

test('T07 AC2 rejects 121 minutes', () => {
  expect(canBook(request(720, 841))).toBe(false);
});

test('T08 AC4 allows a request immediately before a booking', () => {
  expect(canBook(request(570, 600))).toBe(true);
});

test('T09 AC4 rejects a partial overlap', () => {
  expect(canBook(request(630, 690))).toBe(false);
});

test('T10 AC4 rejects a request containing a booking', () => {
  expect(canBook(request(570, 690))).toBe(false);
});

test('T11 AC4 rejects a request inside a booking', () => {
  expect(canBook(request(615, 645))).toBe(false);
});

test('T12 AC4 rejects an identical interval', () => {
  expect(canBook(request(600, 660))).toBe(false);
});

test('T13 AC3 rejects a blocked room', () => {
  expect(canBook(request(660, 720, { blocked: true }))).toBe(false);
});

test('T14 AC4 allows a request when the schedule is empty', () => {
  expect(canBook(request(630, 690, { bookings: [] }))).toBe(true);
});

test('X1 AC1 allows an end at midnight', () => {
  expect(canBook(request(1380, 1440))).toBe(true);
});

test('X2 AC4 allows the gap touching two bookings', () => {
  expect(canBook(request(660, 720, { bookings: [{ start: 600, end: 660 }, { start: 720, end: 780 }] }))).toBe(true);
});

test('AC5 checking an available slot preserves bookings', () => {
  const input = request(720, 780);
  const before = [...input.bookings];
  expect(canBook(input)).toBe(true);
  expect(input.bookings).toEqual(before);
});

Run: npx vitest run
AC1: T02–T05, X1
AC2: T06–T07
AC3: T13
AC4: T01, T08–T12, T14, X2
AC5: the preservation check
AC6: browser check
Unclear: behavior for a reversed existing booking.
```


## 5. Task 4 — review of the first suite

| ID | Test | What I found | Decision | AC or reason |
| --- | --- | --- | --- | --- |
| R1 | T06 and T07 | Both sides of the duration boundary have exact expectations. | Accept | AC2 allows 120 minutes and rejects 121. |
| R2 | AC5 | A shallow array copy shares the booking objects. | Revise | A deep snapshot detects changes within an existing booking as well as changes to the list. |
| R3 | X3 | The suite covered a start equal to the clock and lacked a start strictly before it. | Revise | AC1 now has an explicit start one minute in the past. |

## 6. Task 5 — running, diagnosing, improving

### 6.1 The first run

Vitest ran the preserved first suite on GitHub Actions.

```text
 RUN  v3.2.4 /home/runner/work/se-practice/se-practice/week-07/app

 ✓ src/booking.test.js (17 tests) 4ms

 Test Files  1 passed (1)
      Tests  17 passed (17)
```

| Observed failure | First check | Diagnosis | Next action |
| --- | --- | --- | --- |
| None | Vitest result | All 17 tests passed | Improve coverage and the AC5 assertion after the review. |

### 6.2 The improvement prompt

The deck's improvement prompt was applied in the current Codex conversation. Vitest subsequently confirmed the initial direct result, with all 17 first-suite tests passing. The fresh-chat transcript is unavailable.

```text
Review this test suite against AC1–AC6 and our case table. Identify incorrect expectations, weak assertions, duplicated cases, and missing boundaries.

For each proposed change, explain the requirement and the defect it could detect. Improve the tests without changing correct expectations to match buggy behavior.

Use the actual failure output below. Separate test repairs from implementation fixes.

First-suite result: 17 passed, 0 failed. No failed assertions.
```

I accepted the deep snapshot in the AC5 test and the extra strictly-in-the-past case. The snapshot now detects changes within an existing booking object. The new AC1 test directly distinguishes a past start from a start equal to the current time. No existing expected decision was changed and no implementation fix was needed for the tested cases.

### 6.3 The final run

This Vitest run used the restored implementation after all three isolated mutation runs.

```text
 RUN  v3.2.4 /home/runner/work/se-practice/se-practice/week-07/app

 ✓ src/booking.test.js (18 tests) 4ms

 Test Files  1 passed (1)
      Tests  18 passed (18)
```

## 7. Task 6 — deliberate defects

| Trial | Change | Verdict | Failing test IDs | Observation |
| --- | --- | --- | --- | --- |
| M1 | Changed duration rejection from >120 to >=120 | Detected | T06 | The 120-minute request returned false. |
| M2 | Changed strict overlap operators to inclusive operators | Detected | T01, T08, X2 | Touching endpoints were rejected on one or both sides. |
| M3 | Removed the blocked-room return | Detected | T13 | A free interval in a blocked room returned true. |

The runner restored the original module in a `finally` block. No mutation was committed.

**M1**
```text
 RUN  v3.2.4 /home/runner/work/se-practice/se-practice/week-07/app

 ❯ src/booking.test.js (18 tests | 1 failed) 13ms
   ✓ T01 AC4 allows a request immediately after a booking 1ms
   ✓ T02 AC1 rejects a request that starts now 0ms
   ✓ T03 AC1 rejects a zero-length request 0ms
   ✓ T04 AC1 rejects a reversed request 0ms
   ✓ T05 AC1 rejects an end beyond midnight 0ms
   × T06 AC2 allows exactly 120 minutes 7ms
     → expected false to be true // Object.is equality
   ✓ T07 AC2 rejects 121 minutes 0ms
   ✓ T08 AC4 allows a request immediately before a booking 0ms
   ✓ T09 AC4 rejects a partial overlap 0ms
   ✓ T10 AC4 rejects a request containing a booking 0ms
   ✓ T11 AC4 rejects a request inside a booking 0ms
   ✓ T12 AC4 rejects an identical interval 0ms
   ✓ T13 AC3 rejects a blocked room 0ms
   ✓ T14 AC4 allows a request when the schedule is empty 0ms
   ✓ X1 AC1 allows an end at midnight 0ms
   ✓ X2 AC4 allows the gap touching two bookings 0ms
   ✓ AC5 checking an available slot preserves bookings 0ms
   ✓ X3 AC1 rejects a start one minute before now 0ms

 Test Files  1 failed (1)
      Tests  1 failed | 17 passed (18)
```

**M2**
```text
 RUN  v3.2.4 /home/runner/work/se-practice/se-practice/week-07/app

 ❯ src/booking.test.js (18 tests | 3 failed) 9ms
   × T01 AC4 allows a request immediately after a booking 6ms
     → expected false to be true // Object.is equality
   ✓ T02 AC1 rejects a request that starts now 0ms
   ✓ T03 AC1 rejects a zero-length request 0ms
   ✓ T04 AC1 rejects a reversed request 0ms
   ✓ T05 AC1 rejects an end beyond midnight 0ms
   ✓ T06 AC2 allows exactly 120 minutes 0ms
   ✓ T07 AC2 rejects 121 minutes 0ms
   × T08 AC4 allows a request immediately before a booking 0ms
     → expected false to be true // Object.is equality
   ✓ T09 AC4 rejects a partial overlap 0ms
   ✓ T10 AC4 rejects a request containing a booking 0ms
   ✓ T11 AC4 rejects a request inside a booking 0ms
   ✓ T12 AC4 rejects an identical interval 0ms
   ✓ T13 AC3 rejects a blocked room 0ms
   ✓ T14 AC4 allows a request when the schedule is empty 0ms
   ✓ X1 AC1 allows an end at midnight 0ms
   × X2 AC4 allows the gap touching two bookings 0ms
     → expected false to be true // Object.is equality
   ✓ AC5 checking an available slot preserves bookings 0ms
   ✓ X3 AC1 rejects a start one minute before now 0ms

 Test Files  1 failed (1)
      Tests  3 failed | 15 passed (18)
```

**M3**
```text
 RUN  v3.2.4 /home/runner/work/se-practice/se-practice/week-07/app

 ❯ src/booking.test.js (18 tests | 1 failed) 8ms
   ✓ T01 AC4 allows a request immediately after a booking 1ms
   ✓ T02 AC1 rejects a request that starts now 0ms
   ✓ T03 AC1 rejects a zero-length request 0ms
   ✓ T04 AC1 rejects a reversed request 0ms
   ✓ T05 AC1 rejects an end beyond midnight 0ms
   ✓ T06 AC2 allows exactly 120 minutes 0ms
   ✓ T07 AC2 rejects 121 minutes 0ms
   ✓ T08 AC4 allows a request immediately before a booking 0ms
   ✓ T09 AC4 rejects a partial overlap 0ms
   ✓ T10 AC4 rejects a request containing a booking 0ms
   ✓ T11 AC4 rejects a request inside a booking 0ms
   ✓ T12 AC4 rejects an identical interval 0ms
   × T13 AC3 rejects a blocked room 5ms
     → expected true to be false // Object.is equality
   ✓ T14 AC4 allows a request when the schedule is empty 0ms
   ✓ X1 AC1 allows an end at midnight 0ms
   ✓ X2 AC4 allows the gap touching two bookings 0ms
   ✓ AC5 checking an available slot preserves bookings 0ms
   ✓ X3 AC1 rejects a start one minute before now 0ms

 Test Files  1 failed (1)
      Tests  1 failed | 17 passed (18)
```

## 8. Task 7 — manual UI checks

Codex drove the real browser with Playwright on GitHub Actions. The fixture had a 09:00 clock and a 10:00–11:00 booking. These are automated browser interactions with screenshots.

| Check | Action | Expected | AC | Observation | Verdict |
| --- | --- | --- | --- | --- | --- |
| U1 | Select Room 101 and enter 11:00–12:00 | Available | AC5 | The page displayed Available. [Screenshot](evidence/ui-1.png) | Pass |
| U2 | Keep the interval and select blocked Room 205 | Unavailable with blocked-room reason | AC3, AC5 | The page displayed Unavailable and explained the room was blocked. [Screenshot](evidence/ui-2.png) | Pass |
| U3 | Clear Start time and submit | Explain that start and end are required | AC6 | The form asked for a start and an end time. [Screenshot](evidence/ui-3.png) | Pass |
| U4 | Repeat U1 at 375 px | Readable controls and result | AC6 | Available remained visible in portrait with no horizontal overflow. [Screenshot](evidence/ui-4.png) | Pass |
| U5 | Check the same available slot twice | Same decision and original schedule | AC5 | Both checks left the room schedule unchanged. [Screenshot](evidence/ui-5.png) | Pass |

## 9. Comparison and what still fails

### 9.1 Checks I am keeping as FAIL or ERROR

<!-- checker findings begin -->
| Check | Why it stays |
| --- | --- |
| none | The course checker passed all 33 checks. |
<!-- checker findings end -->

### 9.2 Original and improved suites

| Item | First | Improved |
| --- | --- | --- |
| Case count | 17 | 18 |
| Expected decisions | Exact booleans, including T01–T14 | Same expectations plus X3 |
| Fixture isolation | A new array and booking for each request | Same fixture isolation |
| AC5 assertion | Shallow snapshot of the array | Deep snapshot of the array and its booking objects |
| AC1 boundary | Equal to the clock covered by T02 | Equal to clock and one minute before clock covered separately |
| Evidence | Vitest run, 17 passed | Vitest run, 18 passed, and three isolated mutant runs |

### 9.3 What no AC decides

With a request for 660–720 and an existing booking of `{ start: 700, end: 650 }`, the original function returned `true` in an actual JavaScript call. The first strict overlap condition is false because 660 is greater than 650. The course criteria describe candidate intervals and assume valid schedule entries. A reversed existing booking therefore stays outside the current contract. A production system would have to decide whether to validate or reject such input before checking room availability.

## 10. Conclusion (120–180 words)

*First-person draft prepared with Codex for me to review.*

I used the Week 06 Smart Campus project to separate the booking decision from the page. The most instructive case for me was the 120-minute limit. It is easy to write a test that mirrors the current code, but the requirement is what determines the answer: exactly 120 minutes is allowed and 121 minutes is not. I also learned why the AC5 test must use an available request. Otherwise the function might return before reaching code that could modify the booking list. A deeper snapshot makes this check stronger because it can detect changes inside existing booking objects. In Vitest, the final assertions caught all three deliberate changes: the incorrect duration comparison, the rejection of touching endpoints and the missing blocked-room check. This gives me confidence in the cases I tested. The browser checks showed how the same decision appears on desktop and at phone width. My tests cover these cases, and another browser or malformed schedule data could still reveal a problem.

## 11. Қорғауға арналған қысқа мәтін

Мен Week 06-дағы Smart Campus жобасының жалғасын жасадым. Бөлменің бос екенін анықтайтын логиканы `canBook` функциясына шығардым. Енді сайт та, тесттер де сол бір функцияны қолданады. Мысалы, бір бронь 11:00-де бітсе, келесі бронь дәл 11:00-де бастала алады. Ал 120 минутқа рұқсат бар, 121 минутқа рұқсат жоқ. Тесттерді сынау үшін үш ережені уақытша бір-бірден бұзып көрдік. Үшеуінде де тиісті тест қате көрсетті. Соңында бастапқы функцияны тексергенде 18 тексеріс өтті. Vitest нәтижелері мен браузердегі бес тексерістің скриншоттары есепке кірді.
