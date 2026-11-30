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
  const before = structuredClone(input.bookings);
  expect(canBook(input)).toBe(true);
  expect(input.bookings).toEqual(before);
});

test('X3 AC1 rejects a start one minute before now', () => {
  expect(canBook(request(539, 570))).toBe(false);
});
