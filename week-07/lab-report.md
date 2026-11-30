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
