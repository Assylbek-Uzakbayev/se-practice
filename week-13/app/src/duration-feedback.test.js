import { expect, test } from 'vitest';
import { availabilityReason } from './booking';
import { checkAvailability } from './checker';

test('C3: 121 minutes is too_long and the message explains the 120-minute limit', () => {
  const room = {
    blocked: false,
    bookings: [{ start: 600, end: 660 }, { start: 840, end: 900 }],
  };
  const start = 690;
  const now = 540;
  const end = start + 121;

  expect(availabilityReason({ ...room, start, end, now })).toBe('too_long');
  expect(checkAvailability({ room, start, end, currentMinutes: now })).toEqual({
    available: false,
    reasons: ['121 minutes is too long. A booking can last at most 120 minutes. Choose 120 minutes or less.'],
  });
});
