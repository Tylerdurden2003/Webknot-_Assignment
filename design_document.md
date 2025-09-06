
# Design Document - Campus Event Reporting

## Data to Track
- Event creation: title, type, date range, capacity, college_id, cancelled
- Student registration: event_id, student_id, timestamp
- Attendance: event_id, student_id, present, timestamp
- Feedback: event_id, student_id, rating (1-5), comment

## Database Schema (tables)
- college(id, name)
- event(id, college_id, title, event_type, start_date, end_date, capacity, cancelled)
- student(id, college_id, name, roll)
- registration(id, event_id, student_id, registered_at)  -- unique(event_id, student_id)
- attendance(id, event_id, student_id, present, marked_at) -- unique(event_id, student_id)
- feedback(id, event_id, student_id, rating, comment, submitted_at) -- unique(event_id, student_id)

## API Design (selected endpoints)
- POST /events
- GET /events
- POST /students
- POST /events/{event_id}/register
- POST /events/{event_id}/attendance
- POST /events/{event_id}/feedback

## Workflows
1. Registration: Student selects event -> register API
2. Attendance: Admin marks attendance
3. Feedback: Student submits rating
4. Reporting: Admin requests reports endpoints

## Assumptions & Edge Cases
- Duplicate prevention with unique constraints
- Feedback optional
- Cancelled events possible
- Event IDs globally unique
- Shared DB for all colleges

## Scale considerations
- For scale: use Postgres, indexing, partitioning, pagination
