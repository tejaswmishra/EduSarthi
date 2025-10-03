#!/usr/bin/env python
"""
Quick test script for timetable generation.
"""

import os
import django
import time

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'timetable_scheduler.settings')
django.setup()

from scheduler_app.models import *
from scheduler_app.optimized_genetic_algorithm import OptimizedTimetableGeneticAlgorithm

def test_generation():
    print("🧪 Testing timetable generation...")
    print("=" * 50)
    
    # Check data first
    course_sections = CourseSection.objects.count()
    rooms = Room.objects.count()
    time_slots = TimeSlot.objects.count()
    
    print(f"📊 Data available:")
    print(f"   Course Sections: {course_sections}")
    print(f"   Rooms: {rooms}")
    print(f"   Time Slots: {time_slots}")
    
    if course_sections == 0 or rooms == 0 or time_slots == 0:
        print("❌ Insufficient data. Please run load_sample_data.py first.")
        return
    
    # Test with smaller parameters for faster generation
    print("\n🚀 Starting generation with optimized parameters...")
    start_time = time.time()
    
    try:
        ga = OptimizedTimetableGeneticAlgorithm(
            population_size=30,  # Smaller population
            generations=200,     # Fewer generations
            mutation_rate=0.2,   # Higher mutation rate
            crossover_rate=0.8
        )
        
        # Count entries before
        before_entries = TimetableEntry.objects.count()
        timetable = ga.generate_timetable("Test Timetable")
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Count entries after
        after_entries = TimetableEntry.objects.count()
        created_count = after_entries - before_entries
        
        print(f"\n✅ Generation completed in {duration:.2f} seconds")
        print(f"📋 Timetable ID: {timetable.id}")
        print(f"📝 Timetable Name: {timetable.name}")
        print(f"📊 Entries Created (approx): {created_count}")
        
        # Show some sample entries
        entries = TimetableEntry.objects.all().order_by('-id')[:5]
        print(f"\n📅 Sample Entries:")
        for entry in entries:
            print(f"   {entry.course_section.course.code} - {entry.room.name} - {entry.time_slot.day} {entry.time_slot.start_time}")
        
    except Exception as e:
        print(f"❌ Error during generation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_generation()
