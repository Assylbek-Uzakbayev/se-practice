import { availabilityIssues } from './availabilityRules';

export function canBook({ start, end, now, blocked, bookings }) {
  return !Object.values(availabilityIssues({ start, end, now, blocked, bookings })).some(Boolean);
}
