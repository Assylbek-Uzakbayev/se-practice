# AGENTS.md — Smart Campus Room Availability Checker

Instructions for any coding agent working in this project. Read this file before you change
anything, and follow it over any general habit of yours.

## Project

A React + JavaScript page (Vite) that tells a student whether a campus room is free for a
requested time. The booking rule lives in `src/booking.js` (`canBook`); the page is `src/App.jsx`;
the tests are in `src/booking.test.js`.

Check one fictional room at a time. Do not use real timetables or personal data.

## Acceptance contract

- AC1 Reject start ≥ end and requests in the past.
- AC2 Enforce the maximum allowed duration (120 minutes).
- AC3 Reject a blocked room.
- AC4 Reject overlaps and allow bookings that only touch at endpoints.
- AC5 Return Available / Unavailable without changing booking data.
- AC6 Preserve clear feedback on desktop and mobile.

## Commands

- Install: `npm install`
- Dev server: `npm run dev`
- Tests: `npm test`
- Build: `npm run build`

## You may

- Edit only the files needed for the current task.
- Keep existing dependencies for local checks.
- Do not add login or a database. Do not add secrets, credentials, or .env files.

## Before you finish

- Run the tests before proposing acceptance and verify the build and UI.
- Do not deploy or publish external previews.
