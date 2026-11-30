import { expect, test } from 'vitest';
import { canBook } from './booking';
import { checkAvailability } from './checker';

function request(overrides = {}) {
  return {
    start: 720,
    end: 780,
    now: 540,
    blocked: false,
    bookings: [{ start: 600, end: 660 }],
    ...overrides,
  };
}

test('T01 allows a request touching the end of a booking', () => {
  expect(canBook(request({ start: 660, end: 720 }))).toBe(true);
});

test('T02 rejects equal start and end', () => {
  expect(canBook(request({ start: 720, end: 720 }))).toBe(false);
});

test('T03 rejects a reversed interval', () => {
  expect(canBook(request({ start: 780, end: 720 }))).toBe(false);
});

test('T04 rejects a start in the past', () => {
  expect(canBook(request({ start: 539, end: 590 }))).toBe(false);
});

test('T05 rejects a start at the current time', () => {
  expect(canBook(request({ start: 540, end: 590 }))).toBe(false);
});

test('T06 allows the full 120 minutes', () => {
  expect(canBook(request({ start: 720, end: 840 }))).toBe(true);
});

test('T07 rejects 121 minutes', () => {
  expect(canBook(request({ start: 720, end: 841 }))).toBe(false);
});

test('T08 allows a request touching the start of a booking', () => {
  expect(canBook(request({ start: 560, end: 600 }))).toBe(true);
});

test('T09 rejects overlap at the start of a booking', () => {
  expect(canBook(request({ start: 580, end: 620 }))).toBe(false);
});

test('T10 rejects overlap at the end of a booking', () => {
  expect(canBook(request({ start: 640, end: 680 }))).toBe(false);
});

test('T11 rejects a request contained within a booking', () => {
  expect(canBook(request({ start: 610, end: 630 }))).toBe(false);
});

test('T12 rejects a request containing a booking', () => {
  expect(canBook(request({ start: 580, end: 680 }))).toBe(false);
});

test('T13 rejects a blocked room even with a free interval', () => {
  expect(canBook(request({ blocked: true }))).toBe(false);
});

test('T14 allows a free request with an empty schedule', () => {
  expect(canBook(request({ bookings: [] }))).toBe(true);
});

test('X1 permits midnight as the end-of-day boundary', () => {
  expect(canBook(request({ start: 1380, end: 1440 }))).toBe(true);
});

test('X2 rejects an end beyond the end-of-day boundary', () => {
  expect(canBook(request({ start: 1380, end: 1441 }))).toBe(false);
});

test('AC5 an available request does not change existing bookings', () => {
  const input = request({ start: 660, end: 720 });
  const before = structuredClone(input.bookings);
  expect(canBook(input)).toBe(true);
  expect(input.bookings).toEqual(before);
});

test('BUG-A allows a slot touching bookings on both sides', () => {
  const input = request({
    start: 660,
    end: 720,
    bookings: [{ start: 600, end: 660 }, { start: 720, end: 780 }],
  });
  expect(canBook(input)).toBe(true);
});

test('BUG-B checking a free non-touching slot leaves bookings unchanged', () => {
  const input = request({ start: 720, end: 780 });
  const bookings = input.bookings;
  const before = structuredClone(bookings);
  expect(canBook(input)).toBe(true);
  expect(bookings).toEqual(before);
});

test('R2 AC1: decision and feedback both reject an invalid supplied clock', () => {
  const input = request({ now: NaN });
  const room = { blocked: input.blocked, bookings: input.bookings };
  expect(canBook(input)).toBe(false);
  expect(checkAvailability({
    room,
    start: input.start,
    end: input.end,
    currentMinutes: input.now,
  })).toEqual({
    available: false,
    reasons: ['Start time must be after the current time.'],
  });
});
