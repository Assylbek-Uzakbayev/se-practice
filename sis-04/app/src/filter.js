export function filterRooms(rooms, { attendees, equipment }) {
  if (!Number.isInteger(attendees) || attendees < 0) return [];
  return rooms.filter((room) =>
    room.capacity >= attendees && equipment.every((item) => room.equipment.includes(item))
  );
}
