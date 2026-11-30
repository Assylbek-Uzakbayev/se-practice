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

## 4. Feature extension (Task 2)

### 4.1 What I added

There are four fictional rooms. Their equipment includes projectors, whiteboards and conference cameras. The attendee field and equipment checkboxes feed filterRooms, and the room picker and matching-room cards use that same result. When no room matches, the catalog says “No rooms match these filters” and the check button is disabled. A new room or time clears the old result. The next check uses the new room's blocked flag and bookings.

### 4.2 Demonstration

| Screenshot | What it shows |
| --- | --- |
| [filter-match.png](evidence/filter-match.png) | With 25 attendees plus projector and whiteboard, only Room 101 remains in the catalog and selector. |
| [filter-empty.png](evidence/filter-empty.png) | At 121 attendees, the page shows the empty state and disables the room selector and check. |
| [switch-a.png](evidence/switch-a.png) | Room 101 is Available from 11:30 to 12:30. |
| [switch-b.png](evidence/switch-b.png) | The same 11:30 to 12:30 slot is Unavailable in Room 142 because an existing booking overlaps. |
| [narrow.png](evidence/narrow.png) | At 375 px, 20 attendees and projector selected, Room 310 shows Available for 12:00 to 13:00. |

The screenshots are real Chromium captures. The scripted browser check also verified unchanged schedules, a blocked room, cleared old feedback on selection changes and no horizontal overflow at 375 px.

## 5. Refactoring (Task 3)

### 5.1 Module responsibilities after

| Module or component | Responsibility |
| --- | --- |
| `src/rooms.js` | Fictional catalog, equipment options and catalog presentation helpers. |
| `src/booking.js` | Original canBook and checkRoom, which obtains the selected room's data. |
| `src/filter.js` | The inclusive capacity and all-equipment predicates. |
| `src/App.jsx` | Coordinate filters, validated room selection, time inputs and the current result. |
| `src/RoomFilters.jsx` | Render the attendee and equipment controls. |
| `src/RoomCatalog.jsx` | Render matching-room cards, labels and the empty state. |
| `src/checker.js` | Provide the existing detailed messages for rejected checks. |

Both runtime dependency diagrams were rendered to SVG locally with PlantUML. [Before](diagrams/before.puml) documents the checkpoint. [After](diagrams/after.puml) shows the catalog and filter separated from the booking decision and UI.

### 5.2 Design decisions

| Decision | Alternative I did not take | Why |
| --- | --- | --- |
| Keep matching blocked rooms visible with a label | Hide them as a separate filter policy | F1 and F2 determine discovery, while F3 prevents a blocked room from becoming available even if it matches. |
| Delegate checkRoom to canBook | Reimplement duration and overlap in the page | F5 needs the chosen schedule, while AC1 through AC5 must preserve the exact existing behavior. |
| Clear the result through one field-change path | Store a result independently for each room | F5 requires immediate feedback refresh and the browser check detects stale status after switching. |

### 5.3 Duplication removed

| Before (file / function, what was repeated) | After (where it lives now) |
| --- | --- |
| App.jsx start-time handler duplicated the room handler's result and error reset sequence. | updateBookingField clears the single result object for every booking field. |
| App.jsx end-time handler duplicated that same result and error reset sequence. | The same updateBookingField function handles the end time. |

The two rows count redundant copies of the field reset pattern. The separate rejection-feedback helper remains and was kept out of this refactor.

## 6. Automated tests (Task 4)

### 6.1 Test plan

| ID | Test title (as in the file) | Input → expected |
| --- | --- | --- |
| AC1 | AC1: reject a reversed interval and a start in the past | 750–720 and start 539 with clock 540 → false. |
| AC2 | AC2 B1: exactly 120 minutes is allowed | 720–840 with an empty schedule → true. |
| AC3 | AC3 F3: a matching blocked room is always unavailable | A matching blocked room on a free slot → false. |
| AC4 | AC4 B3: a request can touch an existing booking | 660–720 against 600–660 → true. |
| AC5 | AC5: successful and rejected queries preserve the complete catalog | An allowed and a rejected check → full catalog equals deep copy. |
| F1 | F1 B5: capacity equal to attendee count is included | 8 attendees → room with 8 seats is included. |
| F2 | F2: a room must have every requested item | Projector and whiteboard → only the room with both. |
| F3 | AC3 F3: a matching blocked room is always unavailable | Filter includes the blocked room → checking it returns false. |
| F4 | F4: impossible filters return no matches for the empty state | Above fixture capacity with required equipment → empty array. |
| F5 | F5: the same request changes result when the selected room changes | 630–690, free then busy room → true then false. Unknown ID → false. |
| B1 | AC2 B1: exactly 120 minutes is allowed | 720–840 → true. |
| B2 | AC2 B2: 121 minutes is rejected | 720–841 → false. |
| B3 | AC4 B3: a request can touch an existing booking | Equality with prior booking end → true. |
| B4 | AC4 B4: a request overlapping a booking is rejected | 630–690 against 600–660 → false. |
| B5 | F1 B5: capacity equal to attendee count is included | Capacity 8 and attendees 8 → included. |
| B6 | F1 B6: capacity one below the attendee count is excluded | Capacity 7 and attendees 8 → excluded. |
| INT | INT: filter first and check the available matching room | 8 attendees and both items → matching room is available for 630–690. |

### 6.2 Commands

```sh
npm install
NO_COLOR=1 npx vitest run
npm run build
```

After adding the filter tests, Vitest first could not import the missing filter module. The completed filter brought the suite to 23 passing tests. The room-specific tests initially failed because checkRoom was missing, then passed with the original suite after adding the delegate. No intentionally broken booking implementation was committed.

### 6.3 Final run

```text
npm warn Unknown env config "http-proxy". This will stop working in the next major version of npm. See `npm help npmrc` for supported config options.

 RUN  v3.2.4 /workspace/scratch/92993eb49e91/sis04-repo/sis-04/app

 ✓ src/filter.test.js (4 tests) 4ms
 ✓ src/roomCatalog.test.js (9 tests) 4ms
 ✓ src/booking.test.js (19 tests) 5ms

 Test Files  3 passed (3)
      Tests  32 passed (32)
   Start at  14:25:28
   Duration  341ms (transform 72ms, setup 0ms, collect 104ms, tests 13ms, environment 1ms, prepare 264ms)
```

## 7. Quality evaluation (Task 5)

| Measure | Original | Final | How I obtained it |
| --- | --- | --- | --- |
| Automated tests passed / total | 19/19 | 32/32 | Real Vitest runs at the checkpoint and final implementation in §1.1 and §6.3. |
| Duplicated logic locations removed | Three field handlers each reset result and errors | One shared handler, removing two redundant reset copies | Read the checkpoint and final App.jsx diff and counted the two locations documented in §5.3. |
| Code structure: modules and their responsibilities | 8 tracked files under src including app, catalog, booking, messages and one test file | 13 tracked files under src with filter, components and separate feature and integration tests | Ran git ls-tree -r --name-only for sis-04/app/src at both versions, and compared roles against §5.1. |
| Remaining limitation | Fixed 09:15 reference clock and separate rejection-reason predicates | Still a fixed-clock demo. The feedback predicates remain separate from canBook. | Read App.jsx and checker.js in both revisions and confirmed the fixed clock on the rendered page. |

## 8. AI evidence appendix

The three exchanges below document the staged analysis, planning and implementation review in the current Codex session. They are sectioned records of that work. An independent model or fresh analysis chat was not used.

### 8.1 Exchange 1

**Tool and model:** ChatGPT (Codex), model not displayed.
**Date:** 2026-11-30
**Purpose:** Inspect the unchanged Week 08 baseline.

**Prompt:**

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

**Output used:**

```text
App.jsx repeats result and error resets across its room and time handlers, so a new filter can make stale feedback easier to introduce. data.js contains four capacity values but no equipment lists, and App.jsx enumerates the entire catalog for every selector and card. booking.js and checker.js independently evaluate several time and overlap conditions, so their verdict and explanation can diverge after an edit. The baseline suite tests booking logic but does not cover a filter-to-room workflow. Hide blocked rooms in the filtered picker as one possible presentation choice, or keep them visible with their existing labels.
```

**Problems found:** Hiding blocked rooms is allowed but loses useful context for students.
**Changes made:** Kept blocked matches visible and verified their availability using the booking rules.
**Verified by:** AC3 F3 and the blocked-room Chromium check.

### 8.2 Exchange 2

**Tool and model:** ChatGPT (Codex), model not displayed.
**Date:** 2026-11-30
**Purpose:** Choose the smallest test-first evolution plan.

**Prompt:**

```text
Plan the changes without editing source. Keep canBook unchanged, test capacity equality and all-equipment behavior first, then add room-specific booking checks. Suggest the smallest UI separation that avoids stale results.
```

**Output used:**

```text
Preserve the checkpoint. Add fixed-fixture filter tests, then a rooms module and pure filterRooms. Add a failing room-specific check before implementing checkRoom as a small delegate to canBook. Connect the filter, selector and presentation with common result invalidation. Leave blocked rooms visible with a status label. Update the diagrams and verify the same time interval on two rooms in Chromium.
```

**Problems found:** The analysis could grow into a rewrite of the existing booking rules.
**Changes made:** Left canBook unchanged and added checkRoom after the new fixture test failed.
**Verified by:** Git diff shows the original function is unchanged; the red and green runs support the order.

### 8.3 Exchange 3

**Tool and model:** ChatGPT (Codex), model not displayed.
**Date:** 2026-11-30
**Purpose:** Review how the catalog and eligibility connect to the UI.

**Prompt:**

```text
Review the minimal catalog and UI integration after the module tests. Keep checkRoom as a delegate
to canBook. Check how the picker and the list stay in sync and how stale status is cleared.
```

**Output used:**

```text
Use the same filtered catalog for the chooser and list. Keep blocked matches visible and rely on
checkRoom to reject them. In the form, clear the previous result when the chosen room, a time, or
a filter changes. Preserve the existing feedback helper and verify the unchanged interval across
two different selected rooms before calling the feature done.
```

**Problems found:** A room selector and room cards tied to different arrays could disagree.
**Changes made:** Used one matching list for both and invalidated the old status on input changes.
**Verified by:** F2 and INT tests plus filter-match, filter-empty and room-switch browser captures.

## 9. Checker results and known fails

| Check | Why it still fails |
| --- | --- |
| none | All supplied checker items passed. |

## 10. AI reflection (Task 6)

*First-person draft prepared with Codex for student review.*

I provided the Week 08 file map and the original AC1–AC6 rules before asking for a plan. I also described the new F1–F5 requirements and the limits of the demo. It uses fictional rooms and works locally. The suggestion to keep the old booking function and add a small delegate was useful because the new filter should not affect the meaning of an available interval. I did not take the suggestion to hide blocked matches. A room can match the equipment and capacity filters and still be unavailable, which is information the student should be able to see.

I verified the capacity boundary with fixed fixtures and checked that selecting two equipment items requires both. The room-switch screenshots were important to me because the request stays at 11:30–12:30 in both pictures. The decision changes only because the second room has a different schedule. In the browser I also checked that the old result disappears on a room change and that neither check changes the room data.

The tests influenced the order of the work. I checked the filter first, then tested room lookup, and only then connected the page. That made it easier to separate a filtering mistake from a booking mistake. Next I would define how to share the decision and feedback conditions without disturbing the original interface. I would also test additional browsers at a narrow width, since my screenshots came from Chromium.

## 11. Қорғауға арналған қысқа сөз

Бұл жұмыста мен Smart Campus жобасына төрт бөлмеден тұратын каталог қостым. Пайдаланушы адам санын және қажет жабдықты таңдайды. Тізімде сыйымдылығы жеткілікті және таңдалған жабдықтың бәрі бар бөлмелер ғана қалады. Бөлмені ауыстырғанда ескі нәтиже өшеді, ал келесі тексеріс жаңа бөлменің кестесін қолданады. Мысалы, 11:30–12:30 аралығында 101-бөлме бос, ал 142-бөлмеде сол уақытта бронь бар. Осы екі нәтижені скриншотпен көрсеттім. Бөлме деректерін, сүзгіні және брондау ережесін бөлек модульдерге бөлдім. Бұрынғы 19 тест сақталды, жаңа тесттермен бірге 32 тексеріс өтті.
