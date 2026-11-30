import { useState } from 'react';
import { EQUIPMENT, ROOMS, describeRoom, formatBookings } from './rooms';
import { checkRoom } from './booking';
import { filterRooms } from './filter';
import RoomCatalog from './RoomCatalog';
import RoomFilters from './RoomFilters';
import { checkAvailability } from './checker';
import { hhmmToMinutes, minutesToHHMM } from './timeUtils';

const DEMO_NOW = 9 * 60 + 15;

function applyFilters({ attendees, equipment }) {
  return filterRooms(ROOMS, { attendees: Number(attendees), equipment });
}

export default function App() {
  const [filters, setFilters] = useState({ attendees: '', equipment: [] });
  const [roomId, setRoomId] = useState('');
  const [startStr, setStartStr] = useState('');
  const [endStr, setEndStr] = useState('');
  const [result, setResult] = useState(null);

  const matchingRooms = applyFilters(filters);
  const selectedRoom = matchingRooms.find((room) => room.id === roomId) ?? null;

  function updateBookingField(setValue, value) {
    setValue(value);
    setResult(null);
  }

  function updateFilters(nextFilters) {
    setFilters(nextFilters);
    if (!applyFilters(nextFilters).some((room) => room.id === roomId)) setRoomId('');
    setResult(null);
  }

  function handleCheck(event) {
    event.preventDefault();
    const start = hhmmToMinutes(startStr);
    const end = hhmmToMinutes(endStr);
    const available = checkRoom(matchingRooms, roomId, { start: start ?? NaN, end: end ?? NaN, now: DEMO_NOW });
    const reasons = available ? [] : checkAvailability({
      room: selectedRoom,
      start,
      end,
      currentMinutes: DEMO_NOW,
    }).reasons;
    setResult({ available, reasons });
  }

  function handleReset() {
    setFilters({ attendees: '', equipment: [] });
    setRoomId('');
    setStartStr('');
    setEndStr('');
    setResult(null);
  }

  return (
    <main className="page">
      <header className="page-header">
        <h1 className="page-title">Smart Campus Room Availability Checker</h1>
        <p className="page-subtitle">
          Find a room by capacity and equipment, then check a time against its fictional schedule.
        </p>
      </header>

      <RoomFilters {...filters} options={EQUIPMENT} onChange={updateFilters} />

      <section className="card" aria-label="Room availability check">
        <h2 className="section-title">Check a room</h2>

        <div className="current-time">
          Current time: <strong>{minutesToHHMM(DEMO_NOW)}</strong>
          <span className="field-hint"> (used to enforce &quot;start must be after now&quot;)</span>
        </div>

        <form className="form-grid" onSubmit={handleCheck} noValidate>
          <div className="field full-row">
            <label className="field-label" htmlFor="room">Room</label>
            <select
              id="room"
              value={roomId}
              disabled={!matchingRooms.length}
              onChange={(event) => updateBookingField(setRoomId, event.target.value)}
            >
              <option value="">{matchingRooms.length ? 'Select a room…' : 'No matching rooms'}</option>
              {matchingRooms.map((r) => (
                <option key={r.id} value={r.id}>
                  {describeRoom(r)}
                </option>
              ))}
            </select>
            {selectedRoom && (
              <span className="field-hint">Bookings: {formatBookings(selectedRoom)}</span>
            )}
          </div>

          <div className="field">
            <label className="field-label" htmlFor="start">Start time</label>
            <input
              id="start"
              type="time"
              value={startStr}
              onChange={(event) => updateBookingField(setStartStr, event.target.value)}
            />
            <span className="field-hint">Must be after the current time.</span>
          </div>

          <div className="field">
            <label className="field-label" htmlFor="end">End time</label>
            <input
              id="end"
              type="time"
              value={endStr}
              onChange={(event) => updateBookingField(setEndStr, event.target.value)}
            />
            <span className="field-hint">Max 120 minutes after start.</span>
          </div>

          <div className="actions full-row">
            <button type="submit" className="btn btn-primary" disabled={!matchingRooms.length}>
              Check availability
            </button>
            <button type="button" className="btn btn-secondary" onClick={handleReset}>
              Reset
            </button>
          </div>
        </form>

        {result?.reasons.length > 0 && (
          <ul className="errors" aria-live="polite">
            {result.reasons.map((err, i) => (
              <li key={i}>{err}</li>
            ))}
          </ul>
        )}

        {result && (
          <div
            className={`result ${result.available ? 'result-available' : 'result-unavailable'}`}
            role="status"
            aria-live="polite"
          >
            <div className="result-icon" aria-hidden="true">
              {result.available ? '✓' : '!'}
            </div>
            <div>
              <p className="result-title">
                {result.available ? 'Available' : 'Unavailable'}
              </p>
              <p className="result-detail">
                {selectedRoom ? selectedRoom.name : 'This room'}{' '}
                {startStr && endStr ? `from ${startStr} to ${endStr}` : ''}
                {result.available
                  ? ' is available for that interval.'
                  : ' cannot be booked for that interval.'}
              </p>
            </div>
          </div>
        )}
      </section>

      <RoomCatalog rooms={matchingRooms} />
    </main>
  );
}
