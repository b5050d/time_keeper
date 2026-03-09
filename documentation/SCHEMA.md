# Database Schema:

## Project Table:
- Holds entries per project
- Variables:
    - project_id (INTEGER, auto increments)
    - project_name (String)

## Session Table:
- Holds entries per session, updated as new information comes in per session
- Variables:
    - session_id (INTEGER, auto increments)
    - FOREIGN KEY: project_id
    - session_start_time ()
    - session_end_time
    - session_duration (Float)
    - session_notes (String)

