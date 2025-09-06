# Campus Event Management Platform - Design Document

## 1. Assumptions and Decisions

### Assumptions:
- **Database**: SQLite for minimal setup and portability
- **Backend**: Python Flask for lightweight API
- **Frontend**: HTML/CSS/JS for admin portal
- **Authentication**: Simple session-based (no complex auth for prototype)
- **Event Types**: Hackathons, workshops, tech talks, fests
- **Student Data**: Basic info (ID, name, email, department)
- **Attendance**: Binary (present/absent) with timestamp
- **Feedback**: 1-5 rating scale with optional comments

### Key Decisions:
1. **Minimal UI**: Focus on functionality over aesthetics for prototype
2. **RESTful API**: Standard endpoints for CRUD operations
3. **Single Page Application**: Admin portal with dynamic content loading
4. **SQLite**: No external database dependencies
5. **JSON Responses**: Easy to consume and debug

## 2. Data to Track

### Core Entities:
- **Events**: ID, title, description, date, time, location, capacity, status
- **Students**: ID, name, email, department, year
- **Registrations**: Event ID, Student ID, registration timestamp
- **Attendance**: Event ID, Student ID, check-in timestamp, status
- **Feedback**: Event ID, Student ID, rating (1-5), comments, timestamp

## 3. Database Schema

```sql
-- Events Table
CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    event_date DATE NOT NULL,
    event_time TIME NOT NULL,
    location VARCHAR(100),
    capacity INTEGER DEFAULT 100,
    status VARCHAR(20) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Students Table
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id VARCHAR(20) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(50),
    year INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Registrations Table
CREATE TABLE registrations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES events(id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    UNIQUE(event_id, student_id)
);

-- Attendance Table
CREATE TABLE attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    check_in_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'present',
    FOREIGN KEY (event_id) REFERENCES events(id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    UNIQUE(event_id, student_id)
);

-- Feedback Table
CREATE TABLE feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_id INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    rating INTEGER CHECK (rating >= 1 AND rating <= 5),
    comments TEXT,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES events(id),
    FOREIGN KEY (student_id) REFERENCES students(id),
    UNIQUE(event_id, student_id)
);
```

## 4. API Design

### Event Management:
- `POST /api/events` - Create new event
- `GET /api/events` - List all events
- `GET /api/events/{id}` - Get event details
- `PUT /api/events/{id}` - Update event
- `DELETE /api/events/{id}` - Cancel event

### Student Management:
- `POST /api/students` - Register new student
- `GET /api/students` - List all students
- `GET /api/students/{id}` - Get student details

### Registration:
- `POST /api/registrations` - Register student for event
- `GET /api/registrations/event/{event_id}` - Get event registrations
- `DELETE /api/registrations/{id}` - Cancel registration

### Attendance:
- `POST /api/attendance` - Mark attendance
- `GET /api/attendance/event/{event_id}` - Get event attendance

### Feedback:
- `POST /api/feedback` - Submit feedback
- `GET /api/feedback/event/{event_id}` - Get event feedback

### Reports:
- `GET /api/reports/event-popularity` - Event popularity report
- `GET /api/reports/student-participation` - Student participation report
- `GET /api/reports/top-students` - Top 3 most active students

## 5. Workflows

### Registration Workflow:
1. Student views available events
2. Student selects event and registers
3. System validates capacity and creates registration
4. Student receives confirmation

### Attendance Workflow:
1. Student arrives at event
2. Admin scans student ID or enters student details
3. System marks attendance with timestamp
4. System updates attendance records

### Feedback Workflow:
1. Event concludes
2. Student receives feedback form
3. Student submits rating and comments
4. System stores feedback for reporting

## 6. Edge Cases & Assumptions

### Edge Cases Handled:
- **Duplicate Registrations**: Unique constraint on (event_id, student_id)
- **Capacity Overflow**: Check capacity before registration
- **Missing Feedback**: Optional feedback, not mandatory
- **Cancelled Events**: Status field to handle cancellations
- **Past Events**: Filter events by date for registration

### Additional Assumptions:
- Students can only register once per event
- Attendance can only be marked once per student per event
- Feedback can only be submitted once per student per event
- All timestamps are in UTC
- No complex user roles (admin vs student distinction in UI only)
