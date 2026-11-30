import { expect, test } from 'vitest';
import { filterRooms } from './filter';

const rooms = [
  { id: 'small', name: 'Demo Small', capacity: 7, equipment: ['projector'], blocked: false, bookings: [] },
  { id: 'exact', name: 'Demo Exact', capacity: 8, equipment: ['projector', 'whiteboard'], blocked: false, bookings: [] },
  { id: 'large', name: 'Demo Large', capacity: 16, equipment: ['whiteboard'], blocked: false, bookings: [] },
];

test('F1 B5: capacity equal to attendee count is included', () => {
  expect(filterRooms(rooms, { attendees: 8, equipment: [] }).map((room) => room.id))
    .toEqual(['exact', 'large']);
});

test('F1 B6: capacity one below the attendee count is excluded', () => {
  expect(filterRooms(rooms, { attendees: 8, equipment: [] }).map((room) => room.id))
    .not.toContain('small');
});

test('F2: a room must have every requested item', () => {
  expect(filterRooms(rooms, { attendees: 6, equipment: ['projector', 'whiteboard'] })
    .map((room) => room.id)).toEqual(['exact']);
});

test('F4: impossible filters return no matches for the empty state', () => {
  expect(filterRooms(rooms, { attendees: 17, equipment: ['projector'] })).toEqual([]);
});
