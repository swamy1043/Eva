#!/usr/bin/env python3
"""
Startup script for Campus Event Management System
"""

import subprocess
import sys
import os
import time

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False
    return True

def initialize_data():
    """Initialize sample data"""
    print("🗄️ Initializing sample data...")
    try:
        import test_data
        test_data.init_test_data()
        print("✅ Sample data initialized successfully!")
    except Exception as e:
        print(f"❌ Failed to initialize sample data: {e}")
        return False
    return True

def start_server():
    """Start the Flask server"""
    print("🚀 Starting Campus Event Management System...")
    print("📱 Admin Portal: http://localhost:5000")
    print("🔧 API Base URL: http://localhost:5000/api")
    print("\nPress Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        import app
        app.app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Failed to start server: {e}")

def main():
    """Main startup function"""
    print("🎓 Campus Event Management System")
    print("=" * 40)
    
    # Check if database exists
    if not os.path.exists('campus_events.db'):
        print("📊 Database not found. Initializing...")
        if not initialize_data():
            print("❌ Failed to initialize data. Exiting.")
            return
    
    # Start the server
    start_server()

if __name__ == '__main__':
    main()
