#!/usr/bin/env python3
"""
Test data script for Campus Event Management System
This script populates the database with sample data for testing
"""

import sqlite3
import random
from datetime import datetime, timedelta

def init_test_data():
    """Initialize database with test data"""
    conn = sqlite3.connect('campus_events.db')
    cursor = conn.cursor()
    
    # Initialize database tables first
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
    
    # Clear existing data
    cursor.execute('DELETE FROM feedback')
    cursor.execute('DELETE FROM attendance')
    cursor.execute('DELETE FROM registrations')
    cursor.execute('DELETE FROM students')
    cursor.execute('DELETE FROM events')
    
    # Insert sample events
    events_data = [
        ('Hackathon 2024', 'Annual coding competition', '2024-02-15', '09:00', 'Main Auditorium', 50),
        ('Python Workshop', 'Learn Python basics', '2024-02-20', '14:00', 'Lab 101', 30),
        ('Tech Talk: AI', 'Artificial Intelligence discussion', '2024-02-25', '16:00', 'Conference Room', 100),
        ('Web Development Bootcamp', 'Full-stack web development', '2024-03-01', '10:00', 'Computer Lab', 25),
        ('Data Science Seminar', 'Introduction to Data Science', '2024-03-05', '15:00', 'Lecture Hall A', 80),
        ('Mobile App Development', 'React Native workshop', '2024-03-10', '11:00', 'Lab 102', 40),
        ('Cybersecurity Workshop', 'Security best practices', '2024-03-15', '13:00', 'Lab 103', 35),
        ('Machine Learning Meetup', 'ML algorithms and applications', '2024-03-20', '17:00', 'Conference Room', 60)
    ]
    
    cursor.executemany('''
        INSERT INTO events (title, description, event_date, event_time, location, capacity)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', events_data)
    
    # Insert sample students
    students_data = [
        ('CS001', 'Alice Johnson', 'alice.johnson@university.edu', 'Computer Science', 3),
        ('CS002', 'Bob Smith', 'bob.smith@university.edu', 'Computer Science', 2),
        ('IT001', 'Carol Davis', 'carol.davis@university.edu', 'Information Technology', 4),
        ('IT002', 'David Wilson', 'david.wilson@university.edu', 'Information Technology', 1),
        ('SE001', 'Eva Brown', 'eva.brown@university.edu', 'Software Engineering', 3),
        ('SE002', 'Frank Miller', 'frank.miller@university.edu', 'Software Engineering', 2),
        ('CS003', 'Grace Lee', 'grace.lee@university.edu', 'Computer Science', 4),
        ('IT003', 'Henry Taylor', 'henry.taylor@university.edu', 'Information Technology', 1),
        ('SE003', 'Ivy Chen', 'ivy.chen@university.edu', 'Software Engineering', 3),
        ('CS004', 'Jack Anderson', 'jack.anderson@university.edu', 'Computer Science', 2),
        ('IT004', 'Kate Martinez', 'kate.martinez@university.edu', 'Information Technology', 4),
        ('SE004', 'Leo Garcia', 'leo.garcia@university.edu', 'Software Engineering', 1),
        ('CS005', 'Maya Rodriguez', 'maya.rodriguez@university.edu', 'Computer Science', 3),
        ('IT005', 'Noah Thompson', 'noah.thompson@university.edu', 'Information Technology', 2),
        ('SE005', 'Olivia White', 'olivia.white@university.edu', 'Software Engineering', 4)
    ]
    
    cursor.executemany('''
        INSERT INTO students (student_id, name, email, department, year)
        VALUES (?, ?, ?, ?, ?)
    ''', students_data)
    
    # Get event and student IDs
    events = cursor.execute('SELECT id FROM events').fetchall()
    students = cursor.execute('SELECT id FROM students').fetchall()
    
    # Create random registrations
    registrations = []
    for event_id in events:
        # Random number of registrations per event (60-100% of capacity)
        event_capacity = cursor.execute('SELECT capacity FROM events WHERE id = ?', (event_id[0],)).fetchone()[0]
        max_possible = min(event_capacity, len(students))
        min_registrations = max(1, int(event_capacity * 0.6))
        
        if min_registrations <= max_possible:
            num_registrations = random.randint(min_registrations, max_possible)
        else:
            num_registrations = max_possible
        
        selected_students = random.sample(students, num_registrations)
        for student_id in selected_students:
            registrations.append((event_id[0], student_id[0]))
    
    cursor.executemany('''
        INSERT INTO registrations (event_id, student_id)
        VALUES (?, ?)
    ''', registrations)
    
    # Create random attendance (80-95% of registrations)
    attendance = []
    for reg in registrations:
        if random.random() < 0.85:  # 85% attendance rate
            attendance.append((reg[0], reg[1], 'present'))
    
    cursor.executemany('''
        INSERT INTO attendance (event_id, student_id, status)
        VALUES (?, ?, ?)
    ''', attendance)
    
    # Create random feedback (70-90% of attendance)
    feedback = []
    for att in attendance:
        if random.random() < 0.8:  # 80% feedback rate
            rating = random.randint(1, 5)
            comments = random.choice([
                'Great event!', 'Very informative', 'Could be better', 'Excellent presentation',
                'Good content', 'Needs improvement', 'Amazing experience', 'Well organized',
                'Too basic', 'Perfect level', 'Loved it!', 'Not what I expected'
            ])
            feedback.append((att[0], att[1], rating, comments))
    
    cursor.executemany('''
        INSERT INTO feedback (event_id, student_id, rating, comments)
        VALUES (?, ?, ?, ?)
    ''', feedback)
    
    conn.commit()
    conn.close()
    
    print("✅ Test data initialized successfully!")
    print(f"📊 Created {len(events_data)} events")
    print(f"👥 Created {len(students_data)} students")
    print(f"📝 Created {len(registrations)} registrations")
    print(f"✅ Created {len(attendance)} attendance records")
    print(f"💬 Created {len(feedback)} feedback entries")

if __name__ == '__main__':
    init_test_data()
