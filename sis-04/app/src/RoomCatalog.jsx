import { formatBookings } from './rooms';

export default function RoomCatalog({ rooms }) {
  return (
    <section className="card" aria-label="Matching rooms">
      <h2 className="section-title">Matching rooms</h2>
      {rooms.length ? (
        <ul className="room-list">
          {rooms.map((room) => (
            <li key={room.id} className={`room-item${room.blocked ? ' blocked' : ''}`}>
              <div>
                <div className="room-name">{room.name}</div>
                <div className="room-meta">Seats {room.capacity} · {room.equipment.join(', ')}</div>
                <div className="room-meta">{formatBookings(room)}</div>
              </div>
              <span className={`room-badge ${room.blocked ? 'blocked' : 'open'}`}>
                {room.blocked ? 'Blocked' : 'Open'}
              </span>
            </li>
          ))}
        </ul>
      ) : (
        <p className="field-hint" aria-live="polite">No rooms match these filters.</p>
      )}
    </section>
  );
}
