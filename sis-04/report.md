# SIS #04 — Report: Evolving the Smart Campus Room Availability Checker

**Name:** Uzakbayev Assylbek

**Group:** MON 16-00 (from the existing course declaration)

## 1. Setup and starting point

| Item | Value |
| --- | --- |
| Assistant (tool) | ChatGPT (Codex) |
| Assistant model | not displayed |
| Starting point | week-08 |
| Baseline commit | 7ac8d1e |
| Language (ts or js) | js |
| Vitest version | 3.2.4 |
| Where I ran the tests | Linux workspace terminal |

### 1.1 Baseline run

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/sis04-repo/sis-04/app

 ✓ src/booking.test.js (19 tests) 5ms

 Test Files  1 passed (1)
      Tests  19 passed (19)
   Start at  14:21:44
   Duration  306ms (transform 24ms, setup 0ms, collect 27ms, tests 5ms, environment 0ms, prepare 65ms)
```

## 2. Context for the assistant

### 2.1 Repository map

```text
src/App.jsx — time and room inputs, selected room, status and result-reset handlers.
src/data.js — four fictional rooms and display formatting for the picker and room list.
src/booking.js — the pure canBook decision, including time, duration, blocked flag and overlaps.
src/checker.js — presentation reasons for rejected requests.
src/timeUtils.js — time conversions and the strict overlap predicate used for feedback.
src/booking.test.js — 19 baseline tests for the booking engine.
```

### 2.2 The context message as sent

Context message used for the staged analysis in this Codex session. The exchange record does not claim a separate chat.

```text
Analyze this Week 08 Smart Campus checkpoint before editing any app code. Use this repository map:
src/App.jsx — time and room inputs, selected room, status and result-reset handlers.
src/data.js — four fictional rooms and display formatting for the picker and room list.
src/booking.js — the pure canBook decision, including time, duration, blocked flag and overlaps.
src/checker.js — presentation reasons for rejected requests.
src/timeUtils.js — time conversions and the strict overlap predicate used for feedback.
src/booking.test.js — 19 baseline tests for the booking engine.

Preserve the original rules:
AC1 Reject start ≥ end and past requests.
AC2 Reject durations over 120 minutes.
AC3 Reject a blocked room.
AC4 Reject overlaps, allowing touching endpoints.
AC5 Return Available or Unavailable without mutating bookings.
AC6 Keep clear, responsive feedback on desktop and mobile.

Extension:
F1 Room capacity >= requested attendees.
F2 A matching room has ALL selected equipment.
F3 A blocked room is never available.
F4 Show a clear empty state when there are no matches.
F5 Changing the selected room refreshes the status and uses that room's own bookings.
Use 4+ fictional rooms with independent schedules. No login, payments, live APIs or database. Use fictional data only.
Identify at least three located maintainability risks with evidence and propose a test-first plan. Include a choice about whether blocked rooms should remain visible.
```

## 3. Codebase analysis (Task 1)

### 3.1 Maintainability risks

| # | Risk | Where (file / function) | Evidence | Priority |
| --- | --- | --- | --- | --- |
| 1 | Filters or room changes could leave feedback attached to the wrong selection | src/App.jsx, room and time input handlers | The three handlers each clear result and errors separately. | High |
| 2 | The picker and list cannot share a single filtered catalog yet | src/data.js and src/App.jsx | Rooms have capacity but no equipment, and both views directly map the full ROOMS array. | High |
| 3 | Booking rules and explanations can drift | src/booking.js canBook and src/checker.js checkAvailability | Both implement duration, blocked status and overlap independently. | Medium |
| 4 | No regression covers a filter followed by a room-specific check | src/booking.test.js | The 19 baseline tests call canBook directly and do not cover discovery or room lookup. | Medium |

### 3.2 Improvement plan — before editing

1. Preserve the Week 08 commit and run the inherited suite.
2. Add fixed-fixture tests for inclusive capacity, all equipment and an empty match; add the catalog and filter and run the full suite.
3. Add room-id regression tests and implement a small checkRoom delegate without editing canBook.
4. Bind the picker and visible list to the same matches. Centralize result invalidation and capture desktop and phone evidence.
5. Verify the final build, diagrams, test run and worksheet before declaring numbers.

### 3.3 One AI suggestion I rejected or modified

| Suggestion (as the assistant made it) | Decision | Why — with the AC, F-rule, test or file behind it |
| --- | --- | --- |
| Hide blocked rooms in the filtered picker as one possible presentation choice. | Rejected | F1 and F2 describe capacity and equipment, while F3 governs availability. A matching but blocked room can stay visible with its Blocked label and still return Unavailable. |
