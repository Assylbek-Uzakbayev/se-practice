import { expect, test } from 'vitest';
import { canBook, checkRoom } from './booking';
import { filterRooms } from './filter';

function fixture() {
  return [
    { id: 'free', name: 'Demo Free', capacity: 8, equipment: ['projector', 'whiteboard'], blocked: false, bookings: [] },
    { id: 'busy', name: 'Demo Busy', capacity: 12, equipment: ['projector'], blocked: false, bookings: [{ start: 600, end: 660 }] },
    { id: 'closed', name: 'Demo Closed', capacity: 20, equipment: ['projector'], blocked: true, bookings: [] },
  ];
}

function request(start, end) {
  return { start, end, now: 540 };
}

test('AC1: reject a reversed interval and a start in the past', () => {
  const rooms = fixture();
  expect(checkRoom(rooms, 'free', request(750, 720))).toBe(false);
  expect(checkRoom(rooms, 'free', request(539, 570))).toBe(false);
});

test('AC2 B1: exactly 120 minutes is allowed', () => {
  expect(canBook({ ...request(720, 840), blocked: false, bookings: [] })).toBe(true);
});

test('AC2 B2: 121 minutes is rejected', () => {
  expect(canBook({ ...request(720, 841), blocked: false, bookings: [] })).toBe(false);
});

test('AC3 F3: a matching blocked room is always unavailable', () => {
  const rooms = fixture();
  const matches = filterRooms(rooms, { attendees: 18, equipment: ['projector'] });
  expect(matches.map((room) => room.id)).toEqual(['closed']);
  expect(checkRoom(matches, 'closed', request(720, 780))).toBe(false);
});

test('AC4 B3: a request can touch an existing booking', () => {
  expect(checkRoom(fixture(), 'busy', request(660, 720))).toBe(true);
});

test('AC4 B4: a request overlapping a booking is rejected', () => {
  expect(checkRoom(fixture(), 'busy', request(630, 690))).toBe(false);
});

test('AC5: successful and rejected queries preserve the complete catalog', () => {
  const rooms = fixture();
  const before = structuredClone(rooms);
  expect(checkRoom(rooms, 'busy', request(660, 720))).toBe(true);
  expect(checkRoom(rooms, 'busy', request(630, 690))).toBe(false);
  expect(rooms).toEqual(before);
});

test('F5: the same request changes result when the selected room changes', () => {
  const rooms = fixture();
  const interval = request(630, 690);
  expect(checkRoom(rooms, 'free', interval)).toBe(true);
  expect(checkRoom(rooms, 'busy', interval)).toBe(false);
  expect(checkRoom(rooms, 'unknown', interval)).toBe(false);
});

test('INT: filter first and check the available matching room', () => {
  const rooms = filterRooms(fixture(), { attendees: 8, equipment: ['projector', 'whiteboard'] });
  expect(rooms.map((room) => room.id)).toEqual(['free']);
  expect(checkRoom(rooms, rooms[0].id, request(630, 690))).toBe(true);
});
