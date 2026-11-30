# Week 07 — Lab report

**Name:** Uzakbayev Assylbek

## 1. Setup

| Item | Value |
| --- | --- |
| Project source | Week 06 Smart Campus original export |
| Assistant | ChatGPT (Codex) |
| Exact model | not displayed |
| Where I ran the tests | Pending Vitest runner |
| Test command | `npx vitest run` from `week-07/app` |
| Vitest version | 3.2.4 pinned in package.json. Runtime confirmation pending. |

## 2. Task 1 — baseline and the booking function

| Before extraction | Location |
| --- | --- |
| Decision | `src/checker.js`, called by `src/App.jsx` |
| Time conversion | `src/timeUtils.js` and `src/App.jsx` |
| Feedback | `src/App.jsx`, with validation reasons from the checker |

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

## 5. Task 4 — review of the first suite

| Location | Decision | Reason |
| --- | --- | --- |
| T06 and T07, AC2 | Accept | Keep both exact expectations around the inclusive 120-minute limit. |
| AC5 data snapshot | Revise | A shallow array copy shares booking objects. Use a deep snapshot to catch an in-place change to an existing booking as well as an append. |
| X3, AC1 | Add | Start-now and actually-in-the-past are distinct input values. Add a separate case for a start one minute before the clock. |

## 6. Task 5 — running, diagnosing, improving

### 6.1 The first run

The JavaScript assertions from the preserved first suite were executed directly against `canBook`: **17 passed, 0 failed**. There were no assertion failures to diagnose in that run. The execution environment for Vitest was unavailable, so the Vitest terminal output is pending.

### 6.2 The improvement prompt

The deck's improvement prompt was used in this same conversation with the actual direct assertion results. A fresh-chat transcript and Vitest output are pending.

```text
Review this test suite against AC1–AC6 and our case table. Identify incorrect expectations, weak assertions, duplicated cases, and missing boundaries.

For each proposed change, explain the requirement and the defect it could detect. Improve the tests without changing correct expectations to match buggy behavior.

Use the actual failure output below. Separate test repairs from implementation fixes.

Direct JavaScript assertion run: 17 passed, 0 failed. No failed assertions.
```

I accepted the deep snapshot in the AC5 test and the extra strictly-in-the-past case. The snapshot now detects changes within an existing booking object. The new AC1 test directly distinguishes a past start from a start equal to the current time. No existing expected decision was changed and no implementation fix was needed for the tested cases.

### 6.3 The final run

The restored implementation passed **18 passed, 0 failed** in the direct JavaScript assertion run. Vitest terminal verification is pending.

## 7. Task 6 — deliberate defects

| Trial | Change | Expected detector | Observed test IDs | Verdict |
| --- | --- | --- | --- | --- |
| M1 | Changed duration rejection from >120 to >=120 | T06 | T06 | Detected in direct assertions |
| M2 | Changed strict overlap operators to inclusive operators | T01, T08 | T01, T08, X2 | Detected in direct assertions |
| M3 | Removed the blocked-room return | T13 | T13 | Detected in direct assertions |

Each mutation was applied to a separate in-memory copy. No mutation was committed. The final run in §6.3 used the original implementation.

```text
M1 direct assertions: 17 passed, 1 failed
T06 AC2 allows exactly 120 minutes: expected true, saw false

M2 direct assertions: 15 passed, 3 failed
T01 AC4 allows a request immediately after a booking: expected true, saw false
T08 AC4 allows a request immediately before a booking: expected true, saw false
X2 AC4 allows the gap touching two bookings: expected true, saw false

M3 direct assertions: 17 passed, 1 failed
T13 AC3 rejects a blocked room: expected false, saw true
```

Vitest output for the three trials is pending.

## 8. Task 7 — manual UI checks

| Check | Action | Expected | AC | Observation | Verdict |
| --- | --- | --- | --- | --- | --- |
| U1 | Select Room 101 and enter 11:00–12:00 | Available | AC5 | Browser run pending | Not run |
| U2 | Keep the interval and select blocked Room 205 | Unavailable with blocked-room reason | AC3, AC5 | Browser run pending | Not run |
| U3 | Clear Start time and submit | Explain that start and end are required | AC6 | Browser run pending | Not run |
| U4 | Run U1 at approximately 375 px | Controls and result remain readable | AC6 | Browser run pending | Not run |
| U5 | Run U1 twice and compare the schedule | Same decision and original bookings | AC5 | Browser run pending | Not run |

The five UI screenshots are pending browser access.

## 9. Comparison and what still fails

### 9.1 Checks I am keeping as FAIL or ERROR

The supplied Python checker and declaration validator were not run. Their measured totals and FAIL/ERROR IDs are pending. The report also lacks the required Vitest terminal output, the fresh-chat transcript and the five UI screenshots.

### 9.2 Original and improved suites

| Item | First | Improved |
| --- | --- | --- |
| Case count | 17 | 18 |
| Expected decisions | Exact booleans, including T01–T14 | Same expectations plus X3 |
| Fixture isolation | A new array and booking for each request | Same fixture isolation |
| AC5 assertion | Shallow snapshot of the array | Deep snapshot of the array and its booking objects |
| AC1 boundary | Equal to the clock covered by T02 | Equal to clock and one minute before clock covered separately |
| Evidence | Direct assertion run | Direct assertion run and comparison with the three isolated mutants |

### 9.3 What no AC decides

With a request for 660–720 and an existing booking of `{ start: 700, end: 650 }`, the original function returned `true` in an actual JavaScript call. The first strict overlap condition is false because 660 is greater than 650. The course criteria describe candidate intervals and assume valid schedule entries. A reversed existing booking therefore stays outside the current contract. A production system would have to decide whether to validate or reject such input before checking room availability.

## 10. Conclusion (120–180 words)

*First-person draft prepared with Codex for me to review.*

I used the Week 06 Smart Campus project to separate the booking decision from the page. The most instructive case for me was the 120-minute limit. It is easy to write a test that mirrors the current code, but the requirement is what determines the answer: exactly 120 minutes is allowed and 121 minutes is not. I also learned why the AC5 test must use an available request. Otherwise the function might return before reaching code that could modify the booking list. A deeper snapshot makes this check stronger because it can detect changes inside existing booking objects. In the direct JavaScript run, the final assertions caught all three deliberate changes: the incorrect duration comparison, the rejection of touching endpoints and the missing blocked-room check. This gives me confidence in the cases I tested. The complete Vitest run and manual browser evidence are still needed to verify the runner setup and how clearly the page communicates its result.

## 11. Қорғауға арналған қысқа мәтін

Мен Week 06-дағы Smart Campus жобасының жалғасын жасадым. Бөлменің бос екенін анықтайтын логиканы `canBook` функциясына шығардым. Енді сайт та, тесттер де сол бір функцияны қолданады. Мысалы, бір бронь 11:00-де бітсе, келесі бронь дәл 11:00-де бастала алады. Ал 120 минутқа рұқсат бар, 121 минутқа рұқсат жоқ. Тесттерді сынау үшін үш ережені уақытша бір-бірден бұзып көрдік. Үшеуінде де тиісті тест қате көрсетті. Соңында бастапқы функцияны тексергенде 18 тексеріс өтті. Бұл — тікелей JavaScript нәтижесі. Vitest терминал нәтижесі мен интерфейс скриншоттарын бөлек растау керек.
