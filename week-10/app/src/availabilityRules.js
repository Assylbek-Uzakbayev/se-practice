import { overlap } from './timeUtils';

const DAY_END = 1440;
const MAX_BOOKING_MINUTES = 120;

// Keep the booking decision and its UI explanations based on the same checks.
export function availabilityIssues({ start, end, now, blocked, bookings }) {
  return {
    outsideDay: !(0 <= start && end <= DAY_END),
    invalidOrder: !(start < end),
    notFuture: !(start > now),
    tooLong: end - start > MAX_BOOKING_MINUTES,
    blocked: Boolean(blocked),
    conflictingBooking: bookings.find((booking) => overlap(start, end, booking.start, booking.end)),
  };
}
