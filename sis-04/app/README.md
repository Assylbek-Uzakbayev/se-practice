# Smart Campus room availability

Find fictional rooms by attendee count and required equipment. Pick a matching room and check its own schedule. A matching blocked room remains visible and the decision reports it unavailable.

Run these commands from this directory.

```sh
npm install
npm run dev
npx vitest run
npm run build
```

- `src/rooms.js` holds the catalog and its presentation helpers.
- `src/filter.js` evaluates capacity and equipment.
- `src/booking.js` checks the chosen room through the original booking rules.
- `src/checker.js` supplies feedback for rejected requests.
- `src/App.jsx`, `src/RoomFilters.jsx` and `src/RoomCatalog.jsx` manage and present the current selection.

The demo uses a fixed 09:15 reference clock and fictional schedules.
