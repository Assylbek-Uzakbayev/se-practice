import { expect, test, vi } from 'vitest';
import { availabilityReason, canBook } from './booking';
import { explainAvailability, mockAdapter } from './explain';

function booking(start = '11:00', end = '12:00', blocked = false) {
  const minutes = (time) => Number(time.slice(0, 2)) * 60 + Number(time.slice(3));
  const request = { start: minutes(start), end: minutes(end), now: 540, blocked, bookings: [{ start: 600, end: 660 }] };
  return { roomLabel: 'Demo Room A', start, end, isAvailable: canBook(request), reasonCode: availabilityReason(request) };
}

test('E1 F1/F2: touching endpoint stays available', async () => {
  const input = booking();
  expect(input.reasonCode).toBe('available');
  expect(await explainAvailability(input)).toEqual({
    explanation: 'This room is available for the requested time.',
    isFallback: false,
  });
});

test('E2 F2: overlap is explained using the actual conflict', async () => {
  const input = booking('10:30', '11:30');
  expect(input.reasonCode).toBe('overlap');
  expect((await explainAvailability(input)).explanation).toMatch(/unavailable.*overlaps/);
});

test('E3 F2: a blocked room remains unavailable', async () => {
  const input = booking('11:00', '12:00', true);
  expect(input.reasonCode).toBe('room_blocked');
  expect((await explainAvailability(input)).explanation).toMatch(/blocked/);
});

test('E4 F2/F3: reversed valid clock strings explain an invalid interval', async () => {
  const input = booking('12:30', '12:00');
  expect(input.reasonCode).toBe('invalid_time');
  expect((await explainAvailability(input)).explanation).toMatch(/interval is invalid/);
  await expect(explainAvailability({ ...input, start: '12:99' })).rejects.toThrow(TypeError);
});

test('E5 F2: a start before the reference time has the past reason', async () => {
  const input = booking('08:00', '08:30');
  expect(input.reasonCode).toBe('past_time');
  expect((await explainAvailability(input)).explanation).toMatch(/not in the future/);
});

test('E6 F3: blank label is rejected before the adapter', async () => {
  let calls = 0;
  const adapter = () => { calls += 1; };
  await expect(explainAvailability({ ...booking(), roomLabel: '   ' }, adapter)).rejects.toThrow(TypeError);
  expect(calls).toBe(0);
});

test('E7 F3: labels above the length limit are rejected', async () => {
  await expect(explainAvailability({ ...booking(), roomLabel: 'a'.repeat(500) })).rejects.toThrow(TypeError);
});

test('E8 F4: a never-settling adapter uses the fallback at the timeout', async () => {
  vi.useFakeTimers();
  try {
    const input = booking();
    const pending = explainAvailability(input, () => new Promise(() => {}), 20);
    await vi.advanceTimersByTimeAsync(20);
    expect(await pending).toEqual({ ...mockAdapter(input), isFallback: true });
  } finally {
    vi.useRealTimers();
  }
});

test('E9 F4: a throwing adapter uses the fallback', async () => {
  const input = booking('10:30', '11:30');
  const fail = () => { throw new Error('simulated failure'); };
  expect(await explainAvailability(input, fail)).toEqual({ ...mockAdapter(input), isFallback: true });
});

test('V1 F2: an unverified detail with the correct status uses fallback', async () => {
  const input = booking();
  const invented = () => ({ explanation: 'This room is available because the dean cleared it.' });
  expect(await explainAvailability(input, invented)).toEqual({ ...mockAdapter(input), isFallback: true });
});

test('V2 F4: completed adapters leave no scheduled deadline', async () => {
  vi.useFakeTimers();
  try {
    await explainAvailability(booking());
    expect(vi.getTimerCount()).toBe(0);
    await explainAvailability(booking(), () => { throw new Error('simulated failure'); });
    expect(vi.getTimerCount()).toBe(0);
  } finally {
    vi.useRealTimers();
  }
});
