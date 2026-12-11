# Week 13 reflection draft

This AI-assisted English draft is a starting point for the student’s own reflection.

In Week 13, the booking checker’s feedback for requests over 120 minutes was improved. In C3, the system still rejects a 121-minute request, but the new message explains the limit and what the user can do next. The review raised two useful questions: whether exactly 120 minutes still counts as available in C2, and whether both existing bookings remain unchanged in C7. The test log confirms both. In the partner PR, C7 was also updated to run the booking checks independently and compare the booking list before and after. This showed why even a small wording change benefits from tests at the boundary and a check that existing data stays intact.
