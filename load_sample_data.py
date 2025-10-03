#!/usr/bin/env python
"""
Script to load sample data into the Timetable Scheduler database.
Run this after creating migrations and applying them.
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'timetable_scheduler.settings')
django.setup()

from scheduler_app.models import *

def load_sample_data():
    print("🔄 Loading sample data...")
    
    # Create sample departments
    print("📚 Creating departments...")
    dept_cs, created = Department.objects.get_or_create(
        name='Computer Science', 
        code='CS'
    )
    if created:
        print(f"✅ Created department: {dept_cs.name}")
    
    dept_ee, created = Department.objects.get_or_create(
        name='Electrical Engineering', 
        code='EE'
    )
    if created:
        print(f"✅ Created department: {dept_ee.name}")
    
    dept_me, created = Department.objects.get_or_create(
        name='Mechanical Engineering', 
        code='ME'
    )
    if created:
        print(f"✅ Created department: {dept_me.name}")
    
    dept_math, created = Department.objects.get_or_create(
        name='Mathematics', 
        code='MATH'
    )
    if created:
        print(f"✅ Created department: {dept_math.name}")

    # Create sample teachers
    print("👨‍🏫 Creating teachers...")
    teachers_data = [
        ('Dr. John Smith', 'CS001', dept_cs, 'john.smith@university.edu', '555-0101'),
        ('Dr. Jane Doe', 'CS002', dept_cs, 'jane.doe@university.edu', '555-0102'),
        ('Prof. Mike Johnson', 'EE001', dept_ee, 'mike.johnson@university.edu', '555-0103'),
        ('Dr. Sarah Wilson', 'ME001', dept_me, 'sarah.wilson@university.edu', '555-0104'),
        ('Dr. Alice Brown', 'MATH001', dept_math, 'alice.brown@university.edu', '555-0105'),
    ]

    for name, emp_id, dept, email, phone in teachers_data:
        teacher, created = Teacher.objects.get_or_create(
            employee_id=emp_id,
            defaults={
                'name': name, 
                'department': dept, 
                'email': email,
                'phone': phone
            }
        )
        if created:
            print(f"✅ Created teacher: {teacher.name}")

    # Create sample rooms
    print("🏢 Creating rooms...")
    rooms_data = [
        ('CS101', 50, 'lecture', 'Computer Science Building'),
        ('CS102', 30, 'lab', 'Computer Science Building'),
        ('CS103', 25, 'tutorial', 'Computer Science Building'),
        ('EE201', 60, 'lecture', 'Engineering Building'),
        ('EE202', 35, 'lab', 'Engineering Building'),
        ('ME301', 40, 'lecture', 'Mechanical Building'),
        ('ME302', 30, 'lab', 'Mechanical Building'),
        ('Tutorial1', 25, 'tutorial', 'Main Building'),
        ('Tutorial2', 25, 'tutorial', 'Main Building'),
        ('Seminar1', 20, 'seminar', 'Main Building'),
    ]

    for name, capacity, room_type, building in rooms_data:
        room, created = Room.objects.get_or_create(
            name=name,
            defaults={
                'capacity': capacity, 
                'room_type': room_type, 
                'building': building
            }
        )
        if created:
            print(f"✅ Created room: {room.name}")

    # Create sample courses
    print("📖 Creating courses...")
    courses_data = [
        ('Data Structures', 'CS201', dept_cs, 3, 'theory'),
        ('Programming Lab', 'CS202', dept_cs, 1, 'lab'),
        ('Database Systems', 'CS301', dept_cs, 3, 'theory'),
        ('Software Engineering', 'CS401', dept_cs, 3, 'theory'),
        ('Circuit Analysis', 'EE201', dept_ee, 3, 'theory'),
        ('Electronics Lab', 'EE202', dept_ee, 1, 'lab'),
        ('Thermodynamics', 'ME301', dept_me, 3, 'theory'),
        ('Mechanics Lab', 'ME302', dept_me, 1, 'lab'),
        ('Calculus I', 'MATH101', dept_math, 3, 'theory'),
        ('Linear Algebra', 'MATH201', dept_math, 3, 'theory'),
    ]

    for name, code, dept, credits, course_type in courses_data:
        course, created = Course.objects.get_or_create(
            code=code,
            defaults={
                'name': name, 
                'department': dept, 
                'credits': credits, 
                'course_type': course_type
            }
        )
        if created:
            print(f"✅ Created course: {course.code} - {course.name}")

    # Create sample sections
    print("👥 Creating sections...")
    sections_data = [
        ('CS-A', dept_cs, 2, 1, 30),
        ('CS-B', dept_cs, 2, 1, 25),
        ('CS-C', dept_cs, 3, 1, 28),
        ('EE-A', dept_ee, 2, 1, 35),
        ('EE-B', dept_ee, 3, 1, 32),
        ('ME-A', dept_me, 3, 1, 40),
        ('ME-B', dept_me, 4, 1, 38),
        ('MATH-A', dept_math, 1, 1, 50),
        ('MATH-B', dept_math, 2, 1, 45),
    ]

    for name, dept, year, semester, strength in sections_data:
        section, created = Section.objects.get_or_create(
            name=name,
            defaults={
                'department': dept, 
                'year': year, 
                'semester': semester, 
                'strength': strength
            }
        )
        if created:
            print(f"✅ Created section: {section.name}")

    # Create course sections
    print("🔗 Creating course sections...")
    course_sections_data = [
        ('CS201', 'CS-A', 'CS001', 3),  # Data Structures for CS-A by Dr. John Smith
        ('CS201', 'CS-B', 'CS002', 3),  # Data Structures for CS-B by Dr. Jane Doe
        ('CS202', 'CS-A', 'CS001', 2),  # Programming Lab for CS-A by Dr. John Smith
        ('CS202', 'CS-B', 'CS002', 2),  # Programming Lab for CS-B by Dr. Jane Doe
        ('CS301', 'CS-C', 'CS001', 3),  # Database Systems for CS-C by Dr. John Smith
        ('EE201', 'EE-A', 'EE001', 3),  # Circuit Analysis for EE-A by Prof. Mike Johnson
        ('EE202', 'EE-A', 'EE001', 2),  # Electronics Lab for EE-A by Prof. Mike Johnson
        ('ME301', 'ME-A', 'ME001', 3),  # Thermodynamics for ME-A by Dr. Sarah Wilson
        ('ME302', 'ME-A', 'ME001', 2),  # Mechanics Lab for ME-A by Dr. Sarah Wilson
        ('MATH101', 'MATH-A', 'MATH001', 3),  # Calculus I for MATH-A by Dr. Alice Brown
        ('MATH201', 'MATH-B', 'MATH001', 3),  # Linear Algebra for MATH-B by Dr. Alice Brown
    ]

    for course_code, section_name, teacher_id, hours in course_sections_data:
        try:
            course = Course.objects.get(code=course_code)
            section = Section.objects.get(name=section_name)
            teacher = Teacher.objects.get(employee_id=teacher_id)
            
            course_section, created = CourseSection.objects.get_or_create(
                course=course,
                section=section,
                defaults={
                    'teacher': teacher,
                    'hours_per_week': hours
                }
            )
            if created:
                print(f"✅ Created course section: {course.code} - {section.name}")
        except Exception as e:
            print(f"❌ Error creating course section {course_code}-{section_name}: {e}")

    # Create time slots
    print("⏰ Creating time slots...")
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
            time_slot, created = TimeSlot.objects.get_or_create(
                day=day,
                slot_number=slot_num,
                defaults={
                    'start_time': start_time,
                    'end_time': end_time
                }
            )
            if created:
                print(f"✅ Created time slot: {day} {start_time}-{end_time}")

    print("\n🎉 Sample data loaded successfully!")
    print("\n📊 Summary:")
    print(f"   Departments: {Department.objects.count()}")
    print(f"   Teachers: {Teacher.objects.count()}")
    print(f"   Rooms: {Room.objects.count()}")
    print(f"   Courses: {Course.objects.count()}")
    print(f"   Sections: {Section.objects.count()}")
    print(f"   Course Sections: {CourseSection.objects.count()}")
    print(f"   Time Slots: {TimeSlot.objects.count()}")
    print("\n🚀 You can now generate timetables!")

if __name__ == "__main__":
    load_sample_data()
