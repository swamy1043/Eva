# 🎓 Campus Event Management System

A minimal, efficient web application for managing campus events with comprehensive reporting capabilities.

## 📋 Project Overview

This project implements a **Campus Event Management Platform** with:
- **Admin Portal**: Web interface for creating events, managing students, and generating reports
- **Event Reporting System**: Comprehensive analytics and reporting features
- **Minimal Architecture**: HTML, CSS, JavaScript frontend with Python Flask backend

## 🚀 Features

### Core Functionality
- ✅ **Event Management**: Create, view, and manage campus events
- ✅ **Student Registration**: Register students and manage their profiles
- ✅ **Event Registration**: Students can register for events
- ✅ **Attendance Tracking**: Mark and track student attendance
- ✅ **Feedback Collection**: Collect and analyze event feedback (1-5 rating scale)

### Reporting System
- 📊 **Event Popularity Report**: Events sorted by registration count
- 👥 **Student Participation Report**: Individual student activity tracking
- 🏆 **Top Students Report**: Top 3 most active students
- 📈 **Attendance Analytics**: Attendance percentages and trends

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python Flask
- **Database**: SQLite (minimal setup, no external dependencies)
- **Architecture**: RESTful API with single-page application

## 📁 Project Structure

```
Bro/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── test_data.py          # Sample data generator
├── templates/
│   └── admin.html        # Admin portal interface
├── campus_events.db      # SQLite database (created on first run)
├── DESIGN_DOCUMENT.md    # Comprehensive design documentation
└── README.md            # This file
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

### 3. Access Admin Portal
Open your browser and go to: `http://localhost:5000`

### 4. Load Sample Data (Optional)
```bash
python test_data.py
```

## 📊 Database Schema

The system uses 5 main tables:

- **events**: Event information (title, date, location, capacity)
- **students**: Student profiles (ID, name, email, department)
- **registrations**: Event-student registration mapping
- **attendance**: Attendance tracking with timestamps
- **feedback**: Event feedback and ratings

## 🔧 API Endpoints

### Event Management
- `GET /api/events` - List all events
- `POST /api/events` - Create new event
- `GET /api/events/{id}` - Get event details

### Student Management
- `GET /api/students` - List all students
- `POST /api/students` - Register new student

### Registration & Attendance
- `POST /api/registrations` - Register student for event
- `POST /api/attendance` - Mark attendance
- `POST /api/feedback` - Submit feedback

### Reports
- `GET /api/reports/event-popularity` - Event popularity report
- `GET /api/reports/student-participation` - Student participation report
- `GET /api/reports/top-students` - Top 3 most active students

## 📈 Sample Reports

### Event Popularity Report
Shows events sorted by registration count with attendance percentages.

### Student Participation Report
Tracks individual student activity across all events.

### Top Students Report
Identifies the most active students based on attendance and feedback.

## 🎯 Key Features Demonstrated

1. **Minimal File Size**: Optimized code with no unnecessary dependencies
2. **Clean Architecture**: Separation of concerns with RESTful API
3. **Responsive Design**: Mobile-friendly admin interface
4. **Data Integrity**: Proper foreign key relationships and constraints
5. **Error Handling**: Comprehensive error handling and user feedback
6. **Real-time Updates**: Dynamic content loading without page refreshes

## 🔍 Testing the System

1. **Create Events**: Use the admin portal to create sample events
2. **Register Students**: Add student profiles to the system
3. **Process Registrations**: Register students for events
4. **Mark Attendance**: Track student attendance at events
5. **Collect Feedback**: Submit feedback for events
6. **Generate Reports**: Use the reporting section to view analytics

## 📝 Design Decisions

### Assumptions Made:
- SQLite for minimal setup and portability
- Simple session-based authentication (no complex auth for prototype)
- Binary attendance tracking (present/absent)
- 1-5 rating scale for feedback
- Single admin interface (no role-based access for prototype)

### Edge Cases Handled:
- Duplicate registrations prevention
- Event capacity management
- Optional feedback collection
- Event cancellation support
- Past event filtering

## 🚀 Future Enhancements

- User authentication and role-based access
- Email notifications for events
- Mobile app integration
- Advanced analytics and charts
- Export reports to PDF/Excel
- Real-time notifications
- Event calendar view

## 📞 Support

This is a prototype implementation for the Campus Drive Assignment. The system demonstrates:
- Clean, maintainable code structure
- Comprehensive reporting capabilities
- Minimal resource usage
- Professional development practices

---

**Built with ❤️ for Webknot Technologies Campus Drive Assignment**
