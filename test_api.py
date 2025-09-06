#!/usr/bin/env python3
"""
Test script for Campus Event Management System API
"""

import sqlite3
import json

def test_database():
    """Test database connectivity and data"""
    try:
        conn = sqlite3.connect('campus_events.db')
        cursor = conn.cursor()
        
        # Test events
        events = cursor.execute('SELECT COUNT(*) FROM events').fetchone()[0]
        print(f"✅ Events in database: {events}")
        
        # Test students
        students = cursor.execute('SELECT COUNT(*) FROM students').fetchone()[0]
        print(f"✅ Students in database: {students}")
        
        # Test registrations
        registrations = cursor.execute('SELECT COUNT(*) FROM registrations').fetchone()[0]
        print(f"✅ Registrations in database: {registrations}")
        
        # Test attendance
        attendance = cursor.execute('SELECT COUNT(*) FROM attendance').fetchone()[0]
        print(f"✅ Attendance records in database: {attendance}")
        
        # Test feedback
        feedback = cursor.execute('SELECT COUNT(*) FROM feedback').fetchone()[0]
        print(f"✅ Feedback entries in database: {feedback}")
        
        # Test reports
        print("\n📊 Testing Reports:")
        
        # Event popularity report
        popularity = cursor.execute('''
            SELECT e.title, COUNT(r.id) as registrations, COUNT(a.id) as attendance
            FROM events e
            LEFT JOIN registrations r ON e.id = r.event_id
            LEFT JOIN attendance a ON e.id = a.event_id
            GROUP BY e.id, e.title
            ORDER BY registrations DESC
            LIMIT 3
        ''').fetchall()
        
        print("Top 3 Events by Registration:")
        for event in popularity:
            print(f"  - {event[0]}: {event[1]} registrations, {event[2]} attendance")
        
        # Student participation report
        participation = cursor.execute('''
            SELECT s.name, COUNT(DISTINCT r.event_id) as events_registered, 
                   COUNT(DISTINCT a.event_id) as events_attended
            FROM students s
            LEFT JOIN registrations r ON s.id = r.student_id
            LEFT JOIN attendance a ON s.id = a.student_id
            GROUP BY s.id, s.name
            ORDER BY events_attended DESC
            LIMIT 3
        ''').fetchall()
        
        print("\nTop 3 Students by Participation:")
        for student in participation:
            print(f"  - {student[0]}: {student[1]} registered, {student[2]} attended")
        
        conn.close()
        print("\n✅ Database test completed successfully!")
        
    except Exception as e:
        print(f"❌ Database test failed: {e}")

if __name__ == '__main__':
    test_database()
