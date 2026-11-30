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
