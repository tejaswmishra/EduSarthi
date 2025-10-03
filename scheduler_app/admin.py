from django.contrib import admin
from .models import (
    Department, Teacher, Room, Course, Section, CourseSection,
    TimeSlot, TimetableEntry, Timetable
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name', 'code']
    ordering = ['name']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'employee_id', 'department', 'email']
    list_filter = ['department']
    search_fields = ['name', 'employee_id', 'email']
    ordering = ['name']


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity', 'room_type', 'building']
    list_filter = ['room_type', 'building']
    search_fields = ['name', 'building']
    ordering = ['name']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'department', 'credits', 'course_type']
    list_filter = ['department', 'course_type', 'credits']
    search_fields = ['code', 'name']
    ordering = ['code']


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'year', 'semester', 'strength']
    list_filter = ['department', 'year', 'semester']
    search_fields = ['name']
    ordering = ['department', 'year', 'semester', 'name']


@admin.register(CourseSection)
class CourseSectionAdmin(admin.ModelAdmin):
    list_display = ['course', 'section', 'teacher', 'hours_per_week']
    list_filter = ['course__department', 'section__department', 'teacher__department']
    search_fields = ['course__code', 'course__name', 'section__name', 'teacher__name']
    ordering = ['course', 'section']


@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['day', 'start_time', 'end_time', 'slot_number']
    list_filter = ['day']
    ordering = ['day', 'slot_number']


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ['course_section', 'room', 'time_slot']
    list_filter = ['time_slot__day', 'room__room_type']
    search_fields = ['course_section__course__code', 'course_section__section__name', 'room__name']
    ordering = ['time_slot__day', 'time_slot__start_time', 'room']


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    ordering = ['-created_at']
