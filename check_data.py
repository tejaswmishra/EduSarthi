#!/usr/bin/env python
"""
Script to check if there's enough data for timetable generation.
"""

import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'timetable_scheduler.settings')
django.setup()

from scheduler_app.models import *

def check_data():
    print("🔍 Checking data availability for timetable generation...")
    print("=" * 60)
    
    # Check departments
    dept_count = Department.objects.count()
    print(f"📚 Departments: {dept_count}")
    if dept_count == 0:
        print("❌ No departments found! Add departments first.")
        return False
    
    # Check teachers
    teacher_count = Teacher.objects.count()
    print(f"👨‍🏫 Teachers: {teacher_count}")
    if teacher_count == 0:
        print("❌ No teachers found! Add teachers first.")
        return False
    
    # Check rooms
    room_count = Room.objects.count()
    print(f"🏢 Rooms: {room_count}")
    if room_count == 0:
        print("❌ No rooms found! Add rooms first.")
        return False
    
    # Check courses
    course_count = Course.objects.count()
    print(f"📖 Courses: {course_count}")
    if course_count == 0:
        print("❌ No courses found! Add courses first.")
        return False
    
    # Check sections
    section_count = Section.objects.count()
    print(f"👥 Sections: {section_count}")
    if section_count == 0:
        print("❌ No sections found! Add sections first.")
        return False
    
    # Check course sections
    course_section_count = CourseSection.objects.count()
    print(f"🔗 Course Sections: {course_section_count}")
    if course_section_count == 0:
        print("❌ No course sections found! Add course sections first.")
        return False
    
    # Check time slots
    time_slot_count = TimeSlot.objects.count()
    print(f"⏰ Time Slots: {time_slot_count}")
    if time_slot_count == 0:
        print("❌ No time slots found! Add time slots first.")
        return False
    
    print("=" * 60)
    
    if all([dept_count > 0, teacher_count > 0, room_count > 0, 
            course_count > 0, section_count > 0, course_section_count > 0, time_slot_count > 0]):
        print("✅ All required data is available!")
        print("\n📊 Data Summary:")
        print(f"   - {dept_count} departments")
        print(f"   - {teacher_count} teachers")
        print(f"   - {room_count} rooms")
        print(f"   - {course_count} courses")
        print(f"   - {section_count} sections")
        print(f"   - {course_section_count} course sections")
        print(f"   - {time_slot_count} time slots")
        
        # Check for potential conflicts
        print("\n🔍 Checking for potential issues:")
        
        # Check room capacity vs section strength
        for course_section in CourseSection.objects.all():
            if course_section.section.strength > Room.objects.filter(capacity__gte=course_section.section.strength).count():
                print(f"⚠️  Section {course_section.section.name} has {course_section.section.strength} students but no room can accommodate them")
        
        # Check if teachers are assigned to correct courses
        for course_section in CourseSection.objects.all():
            if course_section.teacher.department != course_section.course.department:
                print(f"⚠️  Teacher {course_section.teacher.name} from {course_section.teacher.department.name} is assigned to course {course_section.course.code} from {course_section.course.department.name}")
        
        return True
    else:
        print("❌ Missing required data. Please add the missing data first.")
        return False

if __name__ == "__main__":
    check_data()





