export default function RoomFilters({ attendees, equipment, options, onChange }) {
  function toggleEquipment(item, checked) {
    const nextEquipment = checked ? [...equipment, item] : equipment.filter((value) => value !== item);
    onChange({ attendees, equipment: nextEquipment });
  }

  return (
    <section className="card" aria-label="Room filters">
      <h2 className="section-title">Filter rooms</h2>
      <div className="form-grid">
        <div className="field">
          <label className="field-label" htmlFor="attendees">Attendees</label>
          <input
            id="attendees"
            type="number"
            min="0"
            step="1"
            inputMode="numeric"
            value={attendees}
            onChange={(event) => onChange({ attendees: event.target.value, equipment })}
          />
        </div>
        <fieldset className="equipment-filters">
          <legend className="field-label">Required equipment</legend>
          {options.map((item) => (
            <label key={item}>
              <input
                type="checkbox"
                checked={equipment.includes(item)}
                onChange={(event) => toggleEquipment(item, event.target.checked)}
              />
              <span>{item}</span>
            </label>
          ))}
        </fieldset>
      </div>
    </section>
  );
}
