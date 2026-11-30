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

```javascript
for (const b of bookings) {
  if (start <= b.end && end >= b.start) return false;
}
```

With the fixture:

javascript

```javascript
start = 660
end = 720
b.start = 600
b.end = 660
```

The condition evaluates as:

javascript

```javascript
660 <= 660 && 720 >= 600
true && true
true
```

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

```javascript
if (start <= b.end && end >= b.start) return false;
```

With:

javascript

```javascript
if (start < b.end && end > b.start) return false;
```

This corrects endpoint handling without changing the other validation rules.

Additional observations:

There is another confirmed design issue:

javascript

```javascript
bookings.push({ start, end });
```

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

```javascript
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
```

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