from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime, date
import os

app = Flask(__name__)
CORS(app)

# Database setup
DB_NAME = 'campus_events.db'

def init_db():
    """Initialize database with required tables"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(100) NOT NULL,
            description TEXT,
            event_date DATE NOT NULL,
            event_time TIME NOT NULL,
            location VARCHAR(100),
            capacity INTEGER DEFAULT 100,
            status VARCHAR(20) DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id VARCHAR(20) UNIQUE NOT NULL,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            department VARCHAR(50),
            year INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events(id),
            FOREIGN KEY (student_id) REFERENCES students(id),
            UNIQUE(event_id, student_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            check_in_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status VARCHAR(20) DEFAULT 'present',
            FOREIGN KEY (event_id) REFERENCES events(id),
            FOREIGN KEY (student_id) REFERENCES students(id),
            UNIQUE(event_id, student_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            rating INTEGER CHECK (rating >= 1 AND rating <= 5),
            comments TEXT,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events(id),
            FOREIGN KEY (student_id) REFERENCES students(id),
            UNIQUE(event_id, student_id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

# Event Management APIs
@app.route('/api/events', methods=['GET'])
def get_events():
    """Get all events"""
    conn = get_db_connection()
    events = conn.execute('SELECT * FROM events WHERE status = "active" ORDER BY event_date, event_time').fetchall()
    conn.close()
    return jsonify([dict(event) for event in events])

@app.route('/api/events', methods=['POST'])
def create_event():
    """Create new event"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO events (title, description, event_date, event_time, location, capacity)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (data['title'], data['description'], data['event_date'], 
          data['event_time'], data['location'], data.get('capacity', 100)))
    
    event_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return jsonify({'id': event_id, 'message': 'Event created successfully'}), 201

@app.route('/api/events/<int:event_id>', methods=['GET'])
def get_event(event_id):
    """Get specific event"""
    conn = get_db_connection()
    event = conn.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    conn.close()
    
    if event:
        return jsonify(dict(event))
    return jsonify({'error': 'Event not found'}), 404

# Student Management APIs
@app.route('/api/students', methods=['POST'])
def create_student():
    """Register new student"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO students (student_id, name, email, department, year)
            VALUES (?, ?, ?, ?, ?)
        ''', (data['student_id'], data['name'], data['email'], 
              data.get('department'), data.get('year')))
        
        student_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({'id': student_id, 'message': 'Student registered successfully'}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Student ID or email already exists'}), 400

@app.route('/api/students', methods=['GET'])
def get_students():
    """Get all students"""
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students ORDER BY name').fetchall()
    conn.close()
    return jsonify([dict(student) for student in students])

# Registration APIs
@app.route('/api/registrations', methods=['POST'])
def register_student():
    """Register student for event"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if event exists and has capacity
    event = conn.execute('SELECT capacity FROM events WHERE id = ?', (data['event_id'],)).fetchone()
    if not event:
        conn.close()
        return jsonify({'error': 'Event not found'}), 404
    
    # Check current registrations
    current_registrations = conn.execute(
        'SELECT COUNT(*) as count FROM registrations WHERE event_id = ?', 
        (data['event_id'],)
    ).fetchone()
    
    if current_registrations['count'] >= event['capacity']:
        conn.close()
        return jsonify({'error': 'Event is full'}), 400
    
    try:
        cursor.execute('''
            INSERT INTO registrations (event_id, student_id)
            VALUES (?, ?)
        ''', (data['event_id'], data['student_id']))
        
        conn.commit()
        conn.close()
        return jsonify({'message': 'Registration successful'}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Student already registered for this event'}), 400

@app.route('/api/registrations/event/<int:event_id>', methods=['GET'])
def get_event_registrations(event_id):
    """Get all registrations for an event"""
    conn = get_db_connection()
    registrations = conn.execute('''
        SELECT r.*, s.name, s.email, s.department
        FROM registrations r
        JOIN students s ON r.student_id = s.id
        WHERE r.event_id = ?
        ORDER BY r.registered_at
    ''', (event_id,)).fetchall()
    conn.close()
    return jsonify([dict(reg) for reg in registrations])

# Attendance APIs
@app.route('/api/attendance', methods=['POST'])
def mark_attendance():
    """Mark student attendance"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO attendance (event_id, student_id, status)
            VALUES (?, ?, ?)
        ''', (data['event_id'], data['student_id'], data.get('status', 'present')))
        
        conn.commit()
        conn.close()
        return jsonify({'message': 'Attendance marked successfully'}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Attendance already marked for this student'}), 400

@app.route('/api/attendance/event/<int:event_id>', methods=['GET'])
def get_event_attendance(event_id):
    """Get attendance for an event"""
    conn = get_db_connection()
    attendance = conn.execute('''
        SELECT a.*, s.name, s.email
        FROM attendance a
        JOIN students s ON a.student_id = s.id
        WHERE a.event_id = ?
        ORDER BY a.check_in_time
    ''', (event_id,)).fetchall()
    conn.close()
    return jsonify([dict(att) for att in attendance])

# Feedback APIs
@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Submit event feedback"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO feedback (event_id, student_id, rating, comments)
            VALUES (?, ?, ?, ?)
        ''', (data['event_id'], data['student_id'], data['rating'], data.get('comments', '')))
        
        conn.commit()
        conn.close()
        return jsonify({'message': 'Feedback submitted successfully'}), 201
    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({'error': 'Feedback already submitted for this event'}), 400

# Reporting APIs
@app.route('/api/reports/event-popularity', methods=['GET'])
def event_popularity_report():
    """Event popularity report - sorted by registrations"""
    conn = get_db_connection()
    report = conn.execute('''
        SELECT e.id, e.title, e.event_date, e.location,
               COUNT(r.id) as total_registrations,
               COUNT(a.id) as attendance_count,
               ROUND(COUNT(a.id) * 100.0 / COUNT(r.id), 2) as attendance_percentage
        FROM events e
        LEFT JOIN registrations r ON e.id = r.event_id
        LEFT JOIN attendance a ON e.id = a.event_id
        WHERE e.status = 'active'
        GROUP BY e.id, e.title, e.event_date, e.location
        ORDER BY total_registrations DESC
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in report])

@app.route('/api/reports/student-participation', methods=['GET'])
def student_participation_report():
    """Student participation report"""
    conn = get_db_connection()
    report = conn.execute('''
        SELECT s.id, s.student_id, s.name, s.department,
               COUNT(DISTINCT r.event_id) as events_registered,
               COUNT(DISTINCT a.event_id) as events_attended,
               ROUND(AVG(f.rating), 2) as avg_feedback_rating
        FROM students s
        LEFT JOIN registrations r ON s.id = r.student_id
        LEFT JOIN attendance a ON s.id = a.student_id
        LEFT JOIN feedback f ON s.id = f.student_id
        GROUP BY s.id, s.student_id, s.name, s.department
        ORDER BY events_attended DESC, events_registered DESC
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in report])

@app.route('/api/reports/top-students', methods=['GET'])
def top_students_report():
    """Top 3 most active students"""
    conn = get_db_connection()
    report = conn.execute('''
        SELECT s.id, s.student_id, s.name, s.department,
               COUNT(DISTINCT a.event_id) as events_attended,
               ROUND(AVG(f.rating), 2) as avg_feedback_rating
        FROM students s
        LEFT JOIN attendance a ON s.id = a.student_id
        LEFT JOIN feedback f ON s.id = f.student_id
        GROUP BY s.id, s.student_id, s.name, s.department
        HAVING events_attended > 0
        ORDER BY events_attended DESC, avg_feedback_rating DESC
        LIMIT 3
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in report])

# Admin Portal Route
@app.route('/')
def admin_portal():
    """Serve admin portal"""
    return render_template('admin.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
