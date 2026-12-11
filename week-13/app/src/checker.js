import { availabilityIssues } from './availabilityRules';

// Returns { available: boolean, reasons: string[] }.
// `currentMinutes` is the supplied current time in minutes-of-day.
// AC5: never mutates state — this is a pure check.
export function checkAvailability({ room, start, end, currentMinutes }) {
  const reasons = [];

  if (!room) {
    return { available: false, reasons: ['Please choose a room.'] };
  }

  if (start == null || end == null) {
    return { available: false, reasons: ['Provide both a start and an end time.'] };
  }
  const issues = availabilityIssues({
    start,
    end,
    now: currentMinutes,
    blocked: room.blocked,
    bookings: room.bookings || [],
  });

  if (issues.outsideDay) {
    reasons.push('Times must be within 00:00–24:00 (0–1440 minutes).');
  }
  if (issues.invalidOrder) {
    reasons.push('Start time must be earlier than end time.');
  }
  if (issues.notFuture) {
    reasons.push('Start time must be after the current time.');
  }

  // AC3: room blocked.
  if (issues.blocked) {
    reasons.push('This room is blocked and cannot be booked.');
  }

  // AC2: booking longer than 120 minutes.
  if (issues.tooLong) {
    reasons.push(`${end - start} minutes is too long. A booking can last at most 120 minutes. Choose 120 minutes or less.`);
  }

  // AC4: overlap with existing bookings (touching endpoints allowed).
  const conflict = issues.conflictingBooking;
  if (conflict) {
    reasons.push(
      'This interval overlaps an existing booking' +
        (conflict.label ? ` (${conflict.label})` : '') +
        '.',
    );
  }

  return { available: reasons.length === 0, reasons };
}
