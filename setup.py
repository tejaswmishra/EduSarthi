#!/usr/bin/env python
"""
Setup script for Timetable Scheduler
This script will help you set up the Django project with all dependencies.
"""

import os
import sys
import subprocess
import django
from django.core.management import execute_from_command_line

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_python():
    """Check if Python is installed and accessible"""
    print("🐍 Checking Python installation...")
    try:
        result = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
        print(f"✅ Python found: {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"❌ Python not found: {e}")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    return run_command(f"{sys.executable} -m pip install -r requirements.txt", "Installing dependencies")

def setup_database():
    """Set up the database"""
    print("🗄️ Setting up database...")
    
    # Make migrations
    if not run_command(f"{sys.executable} manage.py makemigrations", "Creating migrations"):
        return False
    
    # Apply migrations
    if not run_command(f"{sys.executable} manage.py migrate", "Applying migrations"):
        return False
    
    return True

def create_superuser():
    """Create a superuser account"""
    print("👤 Creating superuser account...")
    print("You can skip this step by pressing Ctrl+C")
    
    try:
        run_command(f"{sys.executable} manage.py createsuperuser", "Creating superuser")
        return True
    except KeyboardInterrupt:
        print("⏭️ Skipping superuser creation")
        return True
    except Exception as e:
        print(f"⚠️ Superuser creation failed: {e}")
        return True

def load_sample_data():
    """Load sample data for testing"""
    print("📊 Loading sample data...")
    
    # Create a management command to load sample data
    sample_data_script = """
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'timetable_scheduler.settings')
django.setup()

from scheduler_app.models import *

# Create sample departments
dept_cs, _ = Department.objects.get_or_create(name='Computer Science', code='CS')
dept_ee, _ = Department.objects.get_or_create(name='Electrical Engineering', code='EE')
dept_me, _ = Department.objects.get_or_create(name='Mechanical Engineering', code='ME')

# Create sample teachers
teachers_data = [
    ('Dr. John Smith', 'CS001', dept_cs, 'john.smith@university.edu'),
    ('Dr. Jane Doe', 'CS002', dept_cs, 'jane.doe@university.edu'),
    ('Prof. Mike Johnson', 'EE001', dept_ee, 'mike.johnson@university.edu'),
    ('Dr. Sarah Wilson', 'ME001', dept_me, 'sarah.wilson@university.edu'),
]

for name, emp_id, dept, email in teachers_data:
    Teacher.objects.get_or_create(employee_id=emp_id, defaults={
        'name': name, 'department': dept, 'email': email
    })

# Create sample rooms
rooms_data = [
    ('CS101', 50, 'lecture', 'Computer Science Building'),
    ('CS102', 30, 'lab', 'Computer Science Building'),
    ('EE201', 60, 'lecture', 'Engineering Building'),
    ('ME301', 40, 'lecture', 'Mechanical Building'),
    ('Tutorial1', 25, 'tutorial', 'Main Building'),
]

for name, capacity, room_type, building in rooms_data:
    Room.objects.get_or_create(name=name, defaults={
        'capacity': capacity, 'room_type': room_type, 'building': building
    })

# Create sample courses
courses_data = [
    ('Data Structures', 'CS201', dept_cs, 3, 'theory'),
    ('Programming Lab', 'CS202', dept_cs, 1, 'lab'),
    ('Circuit Analysis', 'EE201', dept_ee, 3, 'theory'),
    ('Thermodynamics', 'ME301', dept_me, 3, 'theory'),
]

for name, code, dept, credits, course_type in courses_data:
    Course.objects.get_or_create(code=code, defaults={
        'name': name, 'department': dept, 'credits': credits, 'course_type': course_type
    })

# Create sample sections
sections_data = [
    ('CS-A', dept_cs, 2, 1, 30),
    ('CS-B', dept_cs, 2, 1, 25),
    ('EE-A', dept_ee, 2, 1, 35),
    ('ME-A', dept_me, 3, 1, 40),
]

for name, dept, year, semester, strength in sections_data:
    Section.objects.get_or_create(name=name, defaults={
        'department': dept, 'year': year, 'semester': semester, 'strength': strength
    })

# Create time slots
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
times = [
    ('09:00', '10:00', 1),
    ('10:00', '11:00', 2),
    ('11:00', '12:00', 3),
    ('12:00', '13:00', 4),
    ('14:00', '15:00', 5),
    ('15:00', '16:00', 6),
    ('16:00', '17:00', 7),
]

for day in days:
    for start_time, end_time, slot_num in times:
        TimeSlot.objects.get_or_create(
            day=day, slot_number=slot_num,
            defaults={'start_time': start_time, 'end_time': end_time}
        )

print("✅ Sample data loaded successfully!")
"""
    
    with open('load_sample_data.py', 'w') as f:
        f.write(sample_data_script)
    
    return run_command(f"{sys.executable} load_sample_data.py", "Loading sample data")

def main():
    """Main setup function"""
    print("🚀 Timetable Scheduler Setup")
    print("=" * 50)
    
    # Check Python
    if not check_python():
        print("❌ Please install Python 3.8+ and try again")
        return False
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        return False
    
    # Set up database
    if not setup_database():
        print("❌ Failed to set up database")
        return False
    
    # Create superuser
    create_superuser()
    
    # Load sample data
    load_sample_data()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run the development server: python manage.py runserver")
    print("2. Open your browser and go to: http://127.0.0.1:8000")
    print("3. Login with your superuser account at: http://127.0.0.1:8000/admin")
    print("4. Start adding your data or generate a sample timetable!")
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed with error: {e}")
        sys.exit(1)
