import { availabilityIssues } from './availabilityRules';

export function availabilityReason(request) {
  const issues = availabilityIssues(request);
  if (issues.outsideDay || issues.invalidOrder) return 'invalid_time';
  if (issues.notFuture) return 'past_time';
  if (issues.tooLong) return 'too_long';
  if (issues.blocked) return 'room_blocked';
  if (issues.conflictingBooking) return 'overlap';
  return 'available';
}

export function canBook(request) {
  return availabilityReason(request) === 'available';
}
