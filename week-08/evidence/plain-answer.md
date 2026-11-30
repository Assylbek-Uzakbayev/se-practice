## Root cause

The failure is caused by an incorrect overlap condition in the booking loop.

Current implementation:

js

```js
if (start <= b.end && end >= b.start) return false;
```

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

```diff
- if (start <= b.end && end >= b.start) return false;
+ if (start < b.end && end > b.start) return false;
```

This allows endpoint-touching bookings while continuing to reject genuine overlaps.

Additional issue discovered: The function also mutates `bookings` by calling `bookings.push()`. This violates AC5, which requires availability checks not to change booking data.

Remove that mutation as well.

The minimal corrected function is:

js

```js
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

## Regression tests

Add the following tests to `src/booking.test.js`.

js

```js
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
```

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