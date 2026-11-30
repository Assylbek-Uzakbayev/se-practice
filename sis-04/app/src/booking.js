export function canBook({ start, end, now, blocked, bookings }) {
  if (!(0 <= start && start < end && end <= 1440)) return false;
  if (!(start > now)) return false;
  if (end - start > 120) return false;
  if (blocked) return false;
  for (const b of bookings) {
    if (start < b.end && end > b.start) return false;
  }
  return true;
}

export function checkRoom(rooms, roomId, { start, end, now }) {
  const room = rooms.find((candidate) => candidate.id === roomId);
  return room !== undefined && canBook({
    start,
    end,
    now,
    blocked: room.blocked,
    bookings: room.bookings,
  });
}
